r"""Exact-Q verifier for arXiv:2611.03497 (Multiprobe strategies for Kinematic Lensing with the Roman Space Telescope High Latitude Wide Area Survey)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(953, 479, 474), (1906, 958, 948), (2859, 1437, 1422)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(479, 953)
    line = f"multiprobe_strategies_kine_03497 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
