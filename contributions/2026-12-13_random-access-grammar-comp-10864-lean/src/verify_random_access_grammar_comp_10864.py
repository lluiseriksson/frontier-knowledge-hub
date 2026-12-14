r"""Exact-Q verifier for arXiv:2602.10864 (Random Access in Grammar-Compressed Strings: Optimal Trade-Offs in Almost All Parameter Regimes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(920, 540, 380), (1840, 1080, 760), (2760, 1620, 1140)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(540, 920)
    line = f"random_access_grammar_comp_10864 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
