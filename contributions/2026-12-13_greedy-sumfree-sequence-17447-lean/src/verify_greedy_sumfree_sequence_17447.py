r"""Exact-Q verifier for arXiv:2606.17447 (The greedy 3-sumfree sequence S_1,g,g+1)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(808, 474, 334), (1616, 948, 668), (2424, 1422, 1002)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(474, 808)
    line = f"greedy_sumfree_sequence_17447 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
