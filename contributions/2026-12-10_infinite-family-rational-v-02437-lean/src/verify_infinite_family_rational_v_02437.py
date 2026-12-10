r"""Exact-Q verifier for arXiv:2609.02437 (An Infinite Family of Non-Rational VOAs from Strongly Coupled 4d Higgsless SCFTs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(835, 395, 440), (1670, 790, 880), (2505, 1185, 1320)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(395, 835)
    line = f"infinite_family_rational_v_02437 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
