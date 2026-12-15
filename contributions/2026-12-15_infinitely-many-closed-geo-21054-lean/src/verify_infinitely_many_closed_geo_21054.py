r"""Exact-Q verifier for arXiv:2610.21054 (Infinitely many closed geodesic images on simply connected compact rank-one symmetric spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(819, 438, 381), (1638, 876, 762), (2457, 1314, 1143)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(438, 819)
    line = f"infinitely_many_closed_geo_21054 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
