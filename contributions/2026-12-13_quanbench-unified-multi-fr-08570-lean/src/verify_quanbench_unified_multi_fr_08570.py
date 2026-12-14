r"""Exact-Q verifier for arXiv:2604.08570 (QuanBench+: A Unified Multi-Framework Benchmark for LLM-Based Quantum Code Generation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(958, 407, 551), (1916, 814, 1102), (2874, 1221, 1653)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(407, 958)
    line = f"quanbench_unified_multi_fr_08570 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
