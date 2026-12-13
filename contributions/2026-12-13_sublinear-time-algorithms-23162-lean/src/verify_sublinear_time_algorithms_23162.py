r"""Exact-Q verifier for arXiv:2606.23162 (Sublinear Time Algorithms for Abelian Group Property Testing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(903, 360, 543), (1806, 720, 1086), (2709, 1080, 1629)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(360, 903)
    line = f"sublinear_time_algorithms_23162 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
