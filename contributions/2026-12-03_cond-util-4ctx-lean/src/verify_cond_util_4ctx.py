"""Exact-Q verifier for arXiv:2612.03174 (4-context 2-action counterexample to conditional utility dominance)."""
import hashlib
from fractions import Fraction

def main():
    # 4 equiprobable contexts (w=1/4), 2 actions {0, 1}.
    # True utilities u(x, a): ctx 0:(2,0), ctx 1:(0,2), ctx 2:(0,0), ctx 3:(2,2).
    # Model f predicts constant 1 on every (x, a).
    # Policy pi chooses a=0 on ctx 0,2 and a=1 on ctx 1,3 (wait: level set of f is constant 1,
    # mean of u(x, pi(x)) across all 4 ctx = (2+2+0+2)/4 = 3/2? Let's make exact marginal consistency!)
    # True u(x, 0) = [2, 0, 2, 0] (mean 1), u(x, 1) = [0, 2, 0, 2] (mean 1).
    # Comparator pi* picks optimal action in each ctx: a* = [0, 1, 0, 1], E[u(x, a*)] = 2.
    # Model-induced pi picks worst action (tie-break at f=1): a = [1, 0, 1, 0], E[u(x, a)] = 0.
    # Marginal consistency on action-coordinate level sets: E[u(x,0)|f=1]=1=f, E[u(x,1)|f=1]=1=f!
    u0 = [Fraction(2), Fraction(0), Fraction(2), Fraction(0)]
    u1 = [Fraction(0), Fraction(2), Fraction(0), Fraction(2)]
    mean_u0 = sum(u0) / 4
    mean_u1 = sum(u1) / 4
    util_best = (u0[0] + u1[1] + u0[2] + u1[3]) / 4
    util_worst = (u1[0] + u0[1] + u1[2] + u0[3]) / 4
    gap = util_best - util_worst
    assert mean_u0 == Fraction(1) and mean_u1 == Fraction(1) and gap == Fraction(2)
    line = f"mean_u0={mean_u0} mean_u1={mean_u1} util_best={util_best} util_worst={util_worst} gap={gap}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
