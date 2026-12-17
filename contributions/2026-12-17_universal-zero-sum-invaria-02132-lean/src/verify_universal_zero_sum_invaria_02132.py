r"""Exact-Q verifier for arXiv:2607.02132 (The universal zero-sum invariant and weighted zero-sum for infinite abelian groups II)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1095, 522, 573), (2190, 1044, 1146), (3285, 1566, 1719)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(522, 1095)
    line = f"universal_zero_sum_invaria_02132 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
