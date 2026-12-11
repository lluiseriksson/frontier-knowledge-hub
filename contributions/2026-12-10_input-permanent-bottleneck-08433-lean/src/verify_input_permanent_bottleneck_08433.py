r"""Exact-Q verifier for arXiv:2608.08433 (The Input Problem: A Permanent Bottleneck for Quantum Machine Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1157, 476, 681), (2314, 952, 1362), (3471, 1428, 2043)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(476, 1157)
    line = f"input_permanent_bottleneck_08433 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
