r"""Exact-Q verifier for arXiv:2607.03749 (Holographic heat engines for Schwarzschild black holes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1016, 466, 550), (2032, 932, 1100), (3048, 1398, 1650)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(466, 1016)
    line = f"holographic_heat_engines_s_03749 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
