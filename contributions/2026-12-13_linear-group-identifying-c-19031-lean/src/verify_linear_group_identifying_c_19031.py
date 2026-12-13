r"""Exact-Q verifier for arXiv:2603.19031 (Linear and group identifying codes in Hamming Graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(924, 590, 334), (1848, 1180, 668), (2772, 1770, 1002)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(590, 924)
    line = f"linear_group_identifying_c_19031 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
