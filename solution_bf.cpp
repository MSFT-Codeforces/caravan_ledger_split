#include <iostream>
#include <vector>
#include <string>
#include <algorithm>
#include <cstdint>

using namespace std;

/*
    Very small BigInt implementation for NON-NEGATIVE integers only.
    Base 1e9, little-endian limbs.
*/
class BigInt {
public:
    static const uint32_t base = 1000000000U;
    vector<uint32_t> limbs; // limbs[0] is least significant

    BigInt() : limbs(1, 0) {}

    BigInt(uint64_t x) {
        if (x == 0) {
            limbs.assign(1, 0);
            return;
        }
        limbs.clear();
        while (x > 0) {
            limbs.push_back(static_cast<uint32_t>(x % base));
            x /= base;
        }
    }

    void trim() {
        while (limbs.size() > 1 && limbs.back() == 0) {
            limbs.pop_back();
        }
    }

    static int compare(const BigInt &a, const BigInt &b) {
        if (a.limbs.size() != b.limbs.size()) {
            return (a.limbs.size() < b.limbs.size()) ? -1 : 1;
        }
        for (size_t i = a.limbs.size(); i-- > 0;) {
            if (a.limbs[i] != b.limbs[i]) {
                return (a.limbs[i] < b.limbs[i]) ? -1 : 1;
            }
        }
        return 0;
    }

    bool operator<(const BigInt &other) const {
        return compare(*this, other) < 0;
    }

    bool operator==(const BigInt &other) const {
        return compare(*this, other) == 0;
    }

    void addUint64(uint64_t x) {
        uint64_t carry = x;
        size_t i = 0;
        while (carry > 0) {
            if (i >= limbs.size()) {
                limbs.push_back(0);
            }
            uint64_t cur = static_cast<uint64_t>(limbs[i]) + (carry % base);
            carry /= base;
            if (cur >= base) {
                cur -= base;
                carry += 1;
            }
            limbs[i] = static_cast<uint32_t>(cur);
            i++;
        }
        trim();
    }

    void addBigInt(const BigInt &other) {
        size_t n = max(limbs.size(), other.limbs.size());
        limbs.resize(n, 0);
        uint64_t carry = 0;

        for (size_t i = 0; i < n; i++) {
            uint64_t cur = carry + limbs[i];
            if (i < other.limbs.size()) {
                cur += other.limbs[i];
            }
            limbs[i] = static_cast<uint32_t>(cur % base);
            carry = cur / base;
        }
        if (carry > 0) {
            limbs.push_back(static_cast<uint32_t>(carry));
        }
        trim();
    }

    // Assumes *this >= other
    void subBigInt(const BigInt &other) {
        int64_t carry = 0;
        for (size_t i = 0; i < limbs.size(); i++) {
            int64_t cur = static_cast<int64_t>(limbs[i]) - carry;
            int64_t sub = (i < other.limbs.size()) ? static_cast<int64_t>(other.limbs[i]) : 0;
            cur -= sub;
            if (cur < 0) {
                cur += base;
                carry = 1;
            } else {
                carry = 0;
            }
            limbs[i] = static_cast<uint32_t>(cur);
        }
        trim();
    }

    static BigInt absDiff(const BigInt &a, const BigInt &b) {
        if (compare(a, b) >= 0) {
            BigInt res = a;
            res.subBigInt(b);
            return res;
        } else {
            BigInt res = b;
            res.subBigInt(a);
            return res;
        }
    }

    string toString() const {
        string s;
        if (limbs.empty()) {
            return "0";
        }
        s = std::to_string(limbs.back());
        for (size_t i = limbs.size() - 1; i-- > 0;) {
            string part = std::to_string(limbs[i]);
            s += string(9 - part.size(), '0') + part;
        }
        return s;
    }
};

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int t;
    cin >> t;
    while (t--) {
        uint64_t n, k, d;
        cin >> n >> k >> d;

        // Brute-force: compute total sum by iterating all terms.
        BigInt totalSum(0);
        BigInt currentValue(k);
        BigInt step(d);

        for (uint64_t j = 1; j <= n; j++) {
            totalSum.addBigInt(currentValue);
            currentValue.addBigInt(step);
        }

        // Scan all split points i = 1..n-1
        BigInt leftSum(0);
        currentValue = BigInt(k);

        BigInt bestU;              // will be set at i=1
        bool bestInitialized = false;
        uint64_t bestCount = 0;
        uint64_t bestIndex = 1;

        for (uint64_t i = 1; i <= n - 1; i++) {
            leftSum.addBigInt(currentValue);

            BigInt rightSum = totalSum;
            rightSum.subBigInt(leftSum);

            BigInt unfair = BigInt::absDiff(leftSum, rightSum);

            if (!bestInitialized || unfair < bestU) {
                bestInitialized = true;
                bestU = unfair;
                bestCount = 1;
                bestIndex = i;
            } else if (unfair == bestU) {
                bestCount += 1;
                if (i < bestIndex) {
                    bestIndex = i;
                }
            }

            currentValue.addBigInt(step);
        }

        cout << bestU.toString() << " " << bestCount << " " << bestIndex << "\n";
    }

    return 0;
}