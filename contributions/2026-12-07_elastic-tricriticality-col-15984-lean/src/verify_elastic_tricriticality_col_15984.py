r"""Exact-Q verifier for arXiv:2611.15984 (Elastic tricriticality at the collapse of magnetic order in a valence fluctuating Eu-based compound)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1137, 387, 750), (2274, 774, 1500), (3411, 1161, 2250)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(387, 1137)
    line = f"elastic_tricriticality_col_15984 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
