Time Limit: **1 second**

Memory Limit: **32 MB**

You are given $n$ cargo crates arranged in order from $1$ to $n$. Their values form an arithmetic progression:

- crate $1$ has value $k$
- each next crate increases by $d$

So the value of crate $j$ is
$$
v_j = k + (j-1)\cdot d
$$

You must split the caravan into two **non-empty** convoys by choosing an index $i$ such that $1 \le i \le n-1$:

- first convoy gets crates $1..i$
- second convoy gets crates $i+1..n$

Define the unfairness of a split at position $i$ as:
$$
U(i) = \left|\sum_{j=1}^{i} v_j - \sum_{j=i+1}^{n} v_j\right|
$$

For each test case, output:

- $u_{\min}$: the minimum possible unfairness over all valid splits
- $cnt$: the number of indices $i$ that achieve $u_{\min}$
- $i_0$: the smallest index $i$ that achieves $u_{\min}$

---

**Input Format:-**

The first line contains an integer $t$ — the number of test cases.

Each of the next $t$ lines contains three integers $n, k, d$.

---

**Output Format:-**

For each test case, print three integers:
```
umin cnt i0
```

---

**Constraints:-**

- $1 \le t \le 10^4$
- $2 \le n \le 10^{18}$
- $1 \le k \le 10^{18}$
- $1 \le d \le 10^{18}$

---
**Examples:-**
 - **Input:**
```
1
20 1 1
```

 - **Output:**
```
0 1 14
```

 - **Input:**
```
1
15 2 2
```

 - **Output:**
```
20 1 10
```

**Note:-**

In the first example, $n=20,k=1,d=1$, so the values are $1,2,\dots,20$ with total sum
$$
T=\frac{20\cdot 21}{2}=210.
$$
We need a split where the prefix sum is as close as possible to $T/2=105$. For $i=14$,
$$
\sum_{j=1}^{14} j=\frac{14\cdot 15}{2}=105,
$$
so both convoys sum to $105$ and the unfairness is $U(14)=|105-105|=0$. Hence $u_{\min}=0$, it is achieved by exactly one index ($cnt=1$), and the smallest such index is $i_0=14$.

In the second example, $n=15,k=2,d=2$, so the values are $2,4,6,\dots,30$ with total sum
$$
T=\frac{15}{2}\bigl(2\cdot 2+(15-1)\cdot 2\bigr)=240.
$$
We want a prefix sum close to $T/2=120$. For $i=10$, the prefix is $2+4+\dots+20$, i.e.
$$
P(10)=2(1+2+\dots+10)=2\cdot \frac{10\cdot 11}{2}=110,
$$
so the suffix sum is $240-110=130$ and
$$
U(10)=|110-130|=20.
$$
Checking nearby splits shows no smaller unfairness occurs, so $u_{\min}=20$, $cnt=1$, and $i_0=10$ (the smallest index achieving $u_{\min}$; if there were ties, we would report the smallest minimizer).