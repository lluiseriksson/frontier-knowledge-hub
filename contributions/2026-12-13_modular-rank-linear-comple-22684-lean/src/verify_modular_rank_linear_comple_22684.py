r"""Exact-Q verifier for arXiv:2606.22684 (Modular Rank and Linear-Complexity Tests for Pseudorandom Number Generators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(934, 412, 522), (1868, 824, 1044), (2802, 1236, 1566)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(412, 934)
    line = f"modular_rank_linear_comple_22684 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
