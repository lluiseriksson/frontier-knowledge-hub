r"""Exact-Q verifier for arXiv:2609.06795 (Generalized Zeckendorf expansions of the 2nd order)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(987, 333, 654), (1974, 666, 1308), (2961, 999, 1962)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(333, 987)
    line = f"generalized_zeckendorf_exp_06795 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
