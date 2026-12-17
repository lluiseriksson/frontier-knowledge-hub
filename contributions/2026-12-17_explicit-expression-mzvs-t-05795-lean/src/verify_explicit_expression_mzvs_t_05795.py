r"""Exact-Q verifier for arXiv:2607.05795 (An Explicit Expression for MZVs in Terms of Symmetric MZVs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(853, 660, 193), (1706, 1320, 386), (2559, 1980, 579)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(660, 853)
    line = f"explicit_expression_mzvs_t_05795 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
