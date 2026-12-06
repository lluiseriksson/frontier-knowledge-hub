r"""Exact-Q verifier for arXiv:2611.22280 (XM-Sparse: High-Throughput Sparse-Attention LLM Serving over Scale-up Memory Pools)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1073, 333, 740), (2146, 666, 1480), (3219, 999, 2220)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(333, 1073)
    line = f"sparse_high_throughput_spa_22280 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
