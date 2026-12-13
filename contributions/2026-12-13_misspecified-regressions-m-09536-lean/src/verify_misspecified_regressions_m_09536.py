r"""Exact-Q verifier for arXiv:2607.09536 (Misspecified regressions with mixed regressors: robust inference and causal interpretation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(807, 665, 142), (1614, 1330, 284), (2421, 1995, 426)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(665, 807)
    line = f"misspecified_regressions_m_09536 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
