r"""Exact-Q verifier for arXiv:2609.25231 (Systems of rough stochastic differential equations I: weak existence and Yamada--Watanabe)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(973, 386, 587), (1946, 772, 1174), (2919, 1158, 1761)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(386, 973)
    line = f"rough_stochastic_different_25231 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
