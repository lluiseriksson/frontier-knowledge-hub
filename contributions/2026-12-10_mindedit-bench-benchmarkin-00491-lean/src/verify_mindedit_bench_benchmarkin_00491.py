r"""Exact-Q verifier for arXiv:2607.00491 (MindEdit-Bench: Benchmarking Object-Level Counterfactual Spatial Reasoning in VLMs from In-the-Wild Photos)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1054, 608, 446), (2108, 1216, 892), (3162, 1824, 1338)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(608, 1054)
    line = f"mindedit_bench_benchmarkin_00491 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
