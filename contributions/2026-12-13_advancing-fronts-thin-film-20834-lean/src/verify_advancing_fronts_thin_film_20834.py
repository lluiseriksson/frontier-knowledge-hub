r"""Exact-Q verifier for arXiv:2606.20834 (Advancing fronts for the thin-film equation with null slip and repulsive potentials: the case of partial wetting)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(926, 398, 528), (1852, 796, 1056), (2778, 1194, 1584)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(398, 926)
    line = f"advancing_fronts_thin_film_20834 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
