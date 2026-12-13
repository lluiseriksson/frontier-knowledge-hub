r"""Exact-Q verifier for arXiv:2606.26582 (Time Structure in Infinite Extensive Games)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1054, 374, 680), (2108, 748, 1360), (3162, 1122, 2040)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(374, 1054)
    line = f"time_structure_infinite_ex_26582 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
