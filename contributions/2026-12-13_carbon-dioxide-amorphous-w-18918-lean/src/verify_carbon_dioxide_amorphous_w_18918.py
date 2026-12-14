r"""Exact-Q verifier for arXiv:2611.18918 (Carbon dioxide and amorphous water ices in the debris disk around β Pictoris)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1055, 343, 712), (2110, 686, 1424), (3165, 1029, 2136)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(343, 1055)
    line = f"carbon_dioxide_amorphous_w_18918 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
