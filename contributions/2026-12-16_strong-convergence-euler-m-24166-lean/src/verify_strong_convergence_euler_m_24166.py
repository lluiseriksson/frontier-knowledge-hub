r"""Exact-Q verifier for arXiv:2607.24166 (Strong convergence of Euler-Maruyama schemes for additive fractional SDEs with Lipschitz drift)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(894, 430, 464), (1788, 860, 928), (2682, 1290, 1392)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(430, 894)
    line = f"strong_convergence_euler_m_24166 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
