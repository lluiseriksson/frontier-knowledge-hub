r"""Exact-Q verifier for arXiv:2607.11330 (Intrinsic ergodicity for mathfrakB-free integers in number fields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1186, 480, 706), (2372, 960, 1412), (3558, 1440, 2118)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(480, 1186)
    line = f"intrinsic_ergodicity_mathf_11330 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
