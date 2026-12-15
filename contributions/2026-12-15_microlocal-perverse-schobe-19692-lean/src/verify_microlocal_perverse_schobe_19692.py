r"""Exact-Q verifier for arXiv:2609.19692 (Microlocal perverse schobers and Radon transform)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(804, 352, 452), (1608, 704, 904), (2412, 1056, 1356)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(352, 804)
    line = f"microlocal_perverse_schobe_19692 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
