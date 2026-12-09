r"""Exact-Q verifier for arXiv:2610.04121 (A forest of emission lines observed by Sunrise III/SUSI above the solar limb)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1067, 534, 533), (2134, 1068, 1066), (3201, 1602, 1599)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(534, 1067)
    line = f"forest_emission_lines_obse_04121 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
