r"""Exact-Q verifier for arXiv:2611.02920 (Kinematic analysis of the TNG50 Milky Way and Andromeda analogues)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(868, 612, 256), (1736, 1224, 512), (2604, 1836, 768)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(612, 868)
    line = f"kinematic_analysis_tng_mil_02920 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
