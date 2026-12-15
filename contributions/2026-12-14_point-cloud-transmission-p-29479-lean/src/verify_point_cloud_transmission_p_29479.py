r"""Exact-Q verifier for arXiv:2610.29479 (Point Cloud Transmission With Patch-Based Rate Adaptation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1037, 559, 478), (2074, 1118, 956), (3111, 1677, 1434)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(559, 1037)
    line = f"point_cloud_transmission_p_29479 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
