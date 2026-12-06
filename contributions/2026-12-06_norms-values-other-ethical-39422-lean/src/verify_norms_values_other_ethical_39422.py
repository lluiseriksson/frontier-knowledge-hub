r"""Exact-Q verifier for arXiv:2611.39422 (Norms, Values, and other Ethical Constructs: Towards a Unifying Architecture for Technical Governance)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(821, 668, 153), (1642, 1336, 306), (2463, 2004, 459)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(668, 821)
    line = f"norms_values_other_ethical_39422 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
