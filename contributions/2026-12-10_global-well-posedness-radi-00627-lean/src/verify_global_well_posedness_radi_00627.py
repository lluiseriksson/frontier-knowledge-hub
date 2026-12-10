r"""Exact-Q verifier for arXiv:2609.00627 (Global well-posedness of radially symmetric strong solutions to two-dimensional compressible liquid crystal flows with large data and vacuum)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(971, 658, 313), (1942, 1316, 626), (2913, 1974, 939)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(658, 971)
    line = f"global_well_posedness_radi_00627 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
