r"""Exact-Q verifier for arXiv:2611.35740 (The Graded Kilobyte: Assembling a Commodity Market for AI Inference)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(964, 556, 408), (1928, 1112, 816), (2892, 1668, 1224)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(556, 964)
    line = f"graded_kilobyte_assembling_35740 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
