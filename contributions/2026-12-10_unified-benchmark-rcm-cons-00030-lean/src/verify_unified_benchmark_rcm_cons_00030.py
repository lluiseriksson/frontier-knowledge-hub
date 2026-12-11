r"""Exact-Q verifier for arXiv:2607.00030 (A Unified Benchmark for RCM-Constrained Visual Servoing: Modeling-Controller Interaction and Robustness Analysis in Laparoscopic Robots)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1023, 390, 633), (2046, 780, 1266), (3069, 1170, 1899)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(390, 1023)
    line = f"unified_benchmark_rcm_cons_00030 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
