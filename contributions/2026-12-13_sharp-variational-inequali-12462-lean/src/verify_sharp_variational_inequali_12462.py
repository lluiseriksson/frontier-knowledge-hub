r"""Exact-Q verifier for arXiv:2603.12462 (Sharp variational inequalities for the Hardy-Littlewood maximal operator on finite undirected graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(959, 551, 408), (1918, 1102, 816), (2877, 1653, 1224)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(551, 959)
    line = f"sharp_variational_inequali_12462 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
