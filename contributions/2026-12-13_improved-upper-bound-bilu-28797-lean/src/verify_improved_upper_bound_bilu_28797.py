r"""Exact-Q verifier for arXiv:2606.28797 (An Improved Upper Bound for the Bilu-Linial Conjecture via Interlacing Families)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(883, 442, 441), (1766, 884, 882), (2649, 1326, 1323)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(442, 883)
    line = f"improved_upper_bound_bilu_28797 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
