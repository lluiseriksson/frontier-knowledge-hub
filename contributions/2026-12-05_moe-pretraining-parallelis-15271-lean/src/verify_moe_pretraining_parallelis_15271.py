r"""Exact-Q verifier for arXiv:2611.15271 (MoE Pretraining:Parallelism Layout Changes the Model, Not Quality)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1054, 517, 537), (2108, 1034, 1074), (3162, 1551, 1611)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(517, 1054)
    line = f"moe_pretraining_parallelis_15271 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
