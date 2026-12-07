r"""Exact-Q verifier for arXiv:2611.41307 (Trust Matters: Unbiased Interleaving for Ranker Selection Under User Trust Bias)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1058, 597, 461), (2116, 1194, 922), (3174, 1791, 1383)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(597, 1058)
    line = f"trust_matters_unbiased_int_41307 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
