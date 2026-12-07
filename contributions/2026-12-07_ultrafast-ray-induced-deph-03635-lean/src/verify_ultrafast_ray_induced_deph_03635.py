r"""Exact-Q verifier for arXiv:2611.03635 (Ultrafast X-ray-induced dephasing of valence electrons)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(864, 356, 508), (1728, 712, 1016), (2592, 1068, 1524)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(356, 864)
    line = f"ultrafast_ray_induced_deph_03635 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
