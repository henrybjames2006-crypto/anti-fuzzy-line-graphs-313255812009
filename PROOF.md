# Resolution of OpenProblems `problem:313255812009` (Anti Fuzzy Line Graphs)

**Target problem**: `openproblems.space` [`problem:313255812009`](https://openproblems.space/problem/313255812009)  
**Source paper**: T. Nusantara, D. Rahmadani, Asmianto, Y. Trisanti, and A. B. Gani, *"Anti Fuzzy Line Graphs"*, *Journal of Physics: Conference Series* **1783** (2021) 012097, [DOI: 10.1088/1742-6596/1783/1/012097](https://doi.org/10.1088/1742-6596/1783/1/012097).

## 1. Exact Statement Recovery from the Source Paper

Although the abstract of Nusantara et al. (2021) states *"We conjecture a necessary and sufficient condition for an anti fuzzy graph to be the anti fuzzy line graph of some anti fuzzy graph"*, in Section 3 (p. 4) that characterization is stated as **Theorem 3.10** (via **Proposition 3.9**), while the paper's actual formal conjecture is **Conjecture 3.11**:

> **Conjecture 3.11 (Nusantara et al., 2021, p. 4).** Let $(\lambda, \omega)$ be the anti fuzzy line graph corresponding to $(\sigma, \mu)$. Suppose that $(\sigma^*, \mu^*)$ is connected. Then:
> - **(a)** There exists a weak isomorphism of $(\sigma, \mu)$ onto $(\lambda, \omega)$ iff $(\sigma^*, \mu^*)$ is a cycle and $\forall v \in \sigma^*, \forall e \in \mu^*$, $\sigma(v) = \mu(e)$ (i.e., $\sigma$ and $\mu$ are constant and take the same value).
> - **(b)** If $f$ is a weak isomorphism of $(\sigma, \mu)$ onto $(\lambda, \omega)$, then $f$ is an isomorphism.

Recall the definitions from Sections 1 and 3 of Nusantara et al. (2021):
- An **anti-fuzzy graph** $(\sigma, \mu)$ on $(V, E)$ satisfies $\sigma : V \to [0, 1]$, $\mu : E \to [0, 1]$, and $\mu(uv) \ge \max\{\sigma(u), \sigma(v)\}$ for all $uv \in E$, with crisp support $\sigma^* = \{v \in V : \sigma(v) > 0\}$ and $\mu^* = \{e \in E : \mu(e) > 0\}$.
- Its **anti-fuzzy line graph** $(\lambda, \omega)$ on $L(G) = (X, Z)$ has $\lambda(S_e) = \mu(e)$ for $e \in E$ and $\omega(S_e S_f) = \max\{\mu(e), \mu(f)\}$ for adjacent distinct edges $e, f \in E$.
- A bijection $f : V \to X$ is a **weak isomorphism** of $(\sigma, \mu)$ onto $(\lambda, \omega)$ iff $f$ is a crisp graph isomorphism $(\sigma^*, \mu^*) \to (\lambda^*, \omega^*)$ satisfying $\sigma(v) \le \lambda(f(v))$ for all $v \in V$ and $\mu(uv) \le \omega(f(u)f(v))$ for all $uv \in E$; it is an **isomorphism** iff equality holds throughout.

---

## 2. Disproof of Conjecture 3.11(a) and Conjecture 3.11(b)

**Both parts (a) and (b) of Conjecture 3.11 are FALSE.**

### Explicit Counterexample on $C_3$

Let $(\sigma^*, \mu^*) = C_3$ with vertices $V = \{v_0, v_1, v_2\}$ and edges $e_0 = v_0v_1$, $e_1 = v_1v_2$, $e_2 = v_2v_0$. Define:
$$\sigma(v_0) = 0.1,\quad \sigma(v_1) = 0.2,\quad \sigma(v_2) = 0.3,$$
$$\mu(e_0) = 0.4,\quad \mu(e_1) = 0.5,\quad \mu(e_2) = 0.6.$$
1. **Valid connected anti-fuzzy graph**: $\mu(v_0v_1) = 0.4 \ge 0.2$, $\mu(v_1v_2) = 0.5 \ge 0.3$, $\mu(v_2v_0) = 0.6 \ge 0.3$, and $C_3$ is connected.
2. **Anti-fuzzy line graph $(\lambda, \omega)$**: Vertices $S_{e_0}, S_{e_1}, S_{e_2}$ have $\lambda(S_{e_0}) = 0.4$, $\lambda(S_{e_1}) = 0.5$, $\lambda(S_{e_2}) = 0.6$, and edges have
   $$\omega(S_{e_0}S_{e_1}) = 0.5,\quad \omega(S_{e_1}S_{e_2}) = 0.6,\quad \omega(S_{e_2}S_{e_0}) = 0.6.$$
3. **Weak isomorphism that is not an isomorphism**: Define $f(v_i) = S_{e_i}$ ($i = 0, 1, 2$). Then $f$ is a crisp isomorphism $C_3 \to L(C_3)$, and:
   - $\sigma(v_0) = 0.1 < 0.4 = \lambda(S_{e_0})$, $\sigma(v_1) = 0.2 < 0.5 = \lambda(S_{e_1})$, $\sigma(v_2) = 0.3 < 0.6 = \lambda(S_{e_2})$;
   - $\mu(e_0) = 0.4 < 0.5 = \omega(S_{e_0}S_{e_1})$, $\mu(e_1) = 0.5 < 0.6 = \omega(S_{e_1}S_{e_2})$, $\mu(e_2) = 0.6 \le 0.6 = \omega(S_{e_2}S_{e_0})$.

Thus $f$ is a weak isomorphism of $(\sigma, \mu)$ onto $(\lambda, \omega)$ while neither $\sigma$ nor $\mu$ is constant, $\sigma(v) \neq \mu(e)$ for all $v, e$, and $f$ is not an isomorphism (strict inequalities hold on all 3 vertices and 2 of 3 edges).

*Why the conjecture failed*: In Mordeson's (1993) fuzzy line graph setting, the fuzzy axiom $\mu(uv) \le \min\{\sigma(u), \sigma(v)\}$ opposes the weak-isomorphism inequality $\sigma(v) \le \mu(f(v))$, forcing equality around any cycle. In anti-fuzzy graphs, $\mu(uv) \ge \max\{\sigma(u), \sigma(v)\}$ points in the *same* direction as $\sigma(v) \le \mu(f(v))$, so the collapse does not occur.

---

## 3. True Necessary and Sufficient Characterizations

### Theorem A (True Characterization of Weak Isomorphism)
Let $(\sigma, \mu)$ be a finite anti-fuzzy graph with connected support $G^* = (\sigma^*, \mu^*)$, and let $(\lambda, \omega)$ be its anti-fuzzy line graph. There exists a weak isomorphism of $(\sigma, \mu)$ onto $(\lambda, \omega)$ **if and only if** $G^*$ is a cycle $C_n$ ($n \ge 3$)—with **no restriction on the weights $\sigma, \mu$** beyond the anti-fuzzy axiom.

*Proof.* ($\Rightarrow$) By Propositions 3.4 and 3.5, any weak isomorphism induces a crisp graph isomorphism $G^* \cong L(G^*)$. A finite connected simple graph is isomorphic to its line graph iff it is a cycle $C_n$ ($n \ge 3$).  
($\Leftarrow$) Label $C_n$ cyclically as $v_0, \dots, v_{n-1}$ with edges $e_i = v_i v_{i+1}$ (indices mod $n$), and set $f(v_i) = S_{e_i}$. Then $f$ is a crisp isomorphism $C_n \to L(C_n)$, and for every $i \in \mathbb{Z}_n$:
$$\sigma(v_i) \le \max\{\sigma(v_i), \sigma(v_{i+1})\} \le \mu(e_i) = \lambda(f(v_i)),$$
$$\mu(v_i v_{i+1}) = \mu(e_i) \le \max\{\mu(e_i), \mu(e_{i+1})\} = \omega(f(v_i) f(v_{i+1})).$$
Hence $f$ is always a weak isomorphism. $\blacksquare$

### Theorem B (True Characterization of Full Isomorphism)
Under the hypotheses of Theorem A, there exists an **isomorphism** of $(\sigma, \mu)$ onto $(\lambda, \omega)$ **if and only if** $G^*$ is a cycle $C_n$ ($n \ge 3$) and $\sigma, \mu$ are constant and equal on $\sigma^*$ and $\mu^*$.

*Proof.* ($\Leftarrow$) Immediate using $f(v_i) = S_{e_i}$.  
($\Rightarrow$) As in Theorem A, $G^* = C_n$ ($n \ge 3$), and any crisp isomorphism $f : C_n \to L(C_n)$ has the form $f(v_i) = S_{e_{\pi(i)}}$ for a dihedral permutation $\pi(i) = (\varepsilon i + r) \bmod n$ ($\varepsilon \in \{+1, -1\}$). Write $s_i := \sigma(v_i)$ and $m_i := \mu(e_i)$. Full isomorphism requires $s_i = m_{\pi(i)}$ and
$$m_i = \max\{m_{\pi(i)}, m_{\pi(i+1)}\} \qquad \forall i \in \mathbb{Z}_n.$$
Let $m_{\min} := \min_{j \in \mathbb{Z}_n} m_j$ and $A := \{i \in \mathbb{Z}_n : m_i = m_{\min}\} \neq \emptyset$. For every $i \in A$, $m_{\min} = m_i = \max\{m_{\pi(i)}, m_{\pi(i+1)}\} \ge m_{\pi(i)}, m_{\pi(i+1)} \ge m_{\min}$, so $\pi(i) \in A$ and $\pi(i + 1) \in A$. Hence $\pi(A) \subseteq A$ and $\pi(A + 1) \subseteq A$. Since $\pi$ is a bijection on the finite set $\mathbb{Z}_n$, $|\pi(A)| = |A|$ gives $\pi(A) = A$, and then $\pi(A + 1) \subseteq \pi(A)$ implies $A + 1 \subseteq A$ by injectivity of $\pi$. A nonempty subset of $\mathbb{Z}_n$ closed under $+1$ must equal $\mathbb{Z}_n$. Therefore $m_i = m_{\min}$ for all $i$, and $s_i = m_{\pi(i)} = m_{\min}$ for all $i$. $\blacksquare$

---

## 4. Repair of Proposition 3.9 and Theorem 3.10 (Anti-Fuzzy Line Graph Characterization)

In Proposition 3.9 (p. 4), Nusantara et al. state the right characterization (**Theorem 3.10**: a finite anti-fuzzy graph $(\tau, \nu)$ is the anti-fuzzy line graph of some anti-fuzzy graph iff $(\tau^*, \nu^*)$ is a line graph and $\nu(uv) = \max\{\tau(u), \tau(v)\}$ for every $uv \in \nu^*$), **but their proof of sufficiency is invalid**: they write *"Any $\sigma$ that yields the property $\mu(uv) \le \max\{\sigma(u), \sigma(v)\}$ will suffice, e.g., $\sigma(v) = 1, \forall v \in V$"*, which reverses the anti-fuzzy axiom $\mu(uv) \ge \max\{\sigma(u), \sigma(v)\}$ and produces an invalid anti-fuzzy graph whenever any $\tau(S_e) < 1$.

**Repaired Proof of Sufficiency**: Let $(\tau^*, \nu^*) = L(G^*)$ for a finite simple graph $G^* = (V, E)$ with no isolated vertices, and suppose $\nu(S_e S_f) = \max\{\tau(S_e), \tau(S_f)\}$ for all $S_e S_f \in \nu^*$. Define:
- $\mu(e) := \tau(S_e) \in (0, 1]$ for all $e \in E$ (and $0$ on non-edges);
- $\sigma(v) := \min\{\mu(e) : e \in E,\ v \in e\} \in (0, 1]$ for every $v \in V$.

Then $\sigma^* = V$, $\mu^* = E$, and for every edge $e = uv \in E$, $\sigma(u) \le \mu(e)$ and $\sigma(v) \le \mu(e)$, so $\mu(uv) \ge \max\{\sigma(u), \sigma(v)\}$. Hence $(\sigma, \mu)$ is a valid anti-fuzzy graph whose anti-fuzzy line graph $(\lambda, \omega)$ satisfies $\lambda(S_e) = \mu(e) = \tau(S_e)$ and $\omega(S_e S_f) = \max\{\mu(e), \mu(f)\} = \nu(S_e S_f)$. $\blacksquare$
