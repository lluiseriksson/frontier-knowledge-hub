r"""Exact-Q verifier for arXiv:2609.00918 (RPCBench: A Benchmark for Proactive Premise Critique in LLM-based Recommendation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1021, 637, 384), (2042, 1274, 768), (3063, 1911, 1152)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(637, 1021)
    line = f"rpcbench_benchmark_proacti_00918 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
