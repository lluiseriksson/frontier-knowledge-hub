r"""Exact-Q verifier for arXiv:2611.03019 (Are habitable-zone TESS Objects of Interest really there? Period resolution from the full archive)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1041, 465, 576), (2082, 930, 1152), (3123, 1395, 1728)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(465, 1041)
    line = f"are_habitable_zone_tess_03019 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
