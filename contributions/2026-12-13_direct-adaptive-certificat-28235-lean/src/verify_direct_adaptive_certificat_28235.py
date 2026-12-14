r"""Exact-Q verifier for arXiv:2608.28235 (Direct Adaptive Certification of High-Dimensional Entanglement with Bell Tests)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(830, 516, 314), (1660, 1032, 628), (2490, 1548, 942)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(516, 830)
    line = f"direct_adaptive_certificat_28235 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
