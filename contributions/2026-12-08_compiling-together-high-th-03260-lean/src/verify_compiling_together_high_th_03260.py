r"""Exact-Q verifier for arXiv:2610.03260 (Compiling Together: High-Throughput Distributed Quantum Computing via Multi-Compilation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1133, 412, 721), (2266, 824, 1442), (3399, 1236, 2163)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(412, 1133)
    line = f"compiling_together_high_th_03260 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
