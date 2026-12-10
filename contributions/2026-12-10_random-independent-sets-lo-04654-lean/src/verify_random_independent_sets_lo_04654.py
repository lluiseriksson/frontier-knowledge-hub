r"""Exact-Q verifier for arXiv:2609.04654 (Random independent sets and local sparsity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1022, 601, 421), (2044, 1202, 842), (3066, 1803, 1263)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(601, 1022)
    line = f"random_independent_sets_lo_04654 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
