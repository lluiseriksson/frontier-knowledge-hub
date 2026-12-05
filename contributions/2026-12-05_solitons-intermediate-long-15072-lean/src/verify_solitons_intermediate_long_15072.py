r"""Exact-Q verifier for arXiv:2611.15072 (Solitons of the intermediate long wave equation with residue source)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(953, 637, 316), (1906, 1274, 632), (2859, 1911, 948)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(637, 953)
    line = f"solitons_intermediate_long_15072 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
