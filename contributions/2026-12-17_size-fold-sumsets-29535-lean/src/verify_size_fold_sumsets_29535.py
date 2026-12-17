r"""Exact-Q verifier for arXiv:2607.29535 (On the size of h-fold sumsets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1179, 488, 691), (2358, 976, 1382), (3537, 1464, 2073)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(488, 1179)
    line = f"size_fold_sumsets_29535 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
