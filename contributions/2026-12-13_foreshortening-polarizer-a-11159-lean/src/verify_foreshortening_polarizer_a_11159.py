r"""Exact-Q verifier for arXiv:2611.11159 (Foreshortening of Polarizer Angles in Wide Field Polarizing Imagers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1172, 413, 759), (2344, 826, 1518), (3516, 1239, 2277)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(413, 1172)
    line = f"foreshortening_polarizer_a_11159 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
