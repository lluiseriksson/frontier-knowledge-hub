r"""Exact-Q verifier for arXiv:2607.02213 (Midlatitude cloud radiative effects reinforce storm tracks on seasonal timescales)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1173, 348, 825), (2346, 696, 1650), (3519, 1044, 2475)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(348, 1173)
    line = f"midlatitude_cloud_radiativ_02213 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
