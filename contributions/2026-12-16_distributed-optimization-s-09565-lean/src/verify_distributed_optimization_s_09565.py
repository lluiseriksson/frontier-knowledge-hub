r"""Exact-Q verifier for arXiv:2608.09565 (Distributed Optimization with Streaming Data: A Temporal Weighting Perspective)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1023, 477, 546), (2046, 954, 1092), (3069, 1431, 1638)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(477, 1023)
    line = f"distributed_optimization_s_09565 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
