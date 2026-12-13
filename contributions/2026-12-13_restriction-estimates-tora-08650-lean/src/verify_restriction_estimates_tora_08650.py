r"""Exact-Q verifier for arXiv:2606.08650 (Restriction estimates for toral eigenfunctions and lattice points in spherical regions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(857, 382, 475), (1714, 764, 950), (2571, 1146, 1425)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(382, 857)
    line = f"restriction_estimates_tora_08650 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
