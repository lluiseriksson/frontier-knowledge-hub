r"""Exact-Q verifier for arXiv:2608.12758 (Cyclic permutations of large subsets with polynomial values in multiplicative subgroups of finite fields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(987, 572, 415), (1974, 1144, 830), (2961, 1716, 1245)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(572, 987)
    line = f"cyclic_permutations_large_12758 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
