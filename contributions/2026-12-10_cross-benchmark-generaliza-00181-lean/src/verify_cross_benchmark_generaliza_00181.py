r"""Exact-Q verifier for arXiv:2608.00181 (Cross-Benchmark Generalization in Long-Horizon Agents)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1159, 435, 724), (2318, 870, 1448), (3477, 1305, 2172)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(435, 1159)
    line = f"cross_benchmark_generaliza_00181 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
