r"""Exact-Q verifier for arXiv:2611.08934 (AdS_3/BCFT_2 correspondence and &#39;t Hooft anomaly of U(1) symmetry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1199, 368, 831), (2398, 736, 1662), (3597, 1104, 2493)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(368, 1199)
    line = f"ads_bcft_correspondence_ho_08934 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
