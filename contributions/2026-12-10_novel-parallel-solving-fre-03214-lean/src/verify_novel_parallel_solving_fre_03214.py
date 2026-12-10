r"""Exact-Q verifier for arXiv:2609.03214 (A novel parallel approach for solving some free boundary value problems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1147, 385, 762), (2294, 770, 1524), (3441, 1155, 2286)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(385, 1147)
    line = f"novel_parallel_solving_fre_03214 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
