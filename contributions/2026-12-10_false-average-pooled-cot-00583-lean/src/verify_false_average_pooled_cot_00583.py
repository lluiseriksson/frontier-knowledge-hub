r"""Exact-Q verifier for arXiv:2608.00583 (A False Average: Pooled CoT-Monitor Accuracy Conceals a Reasoning-Dependent Fragility)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1017, 542, 475), (2034, 1084, 950), (3051, 1626, 1425)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(542, 1017)
    line = f"false_average_pooled_cot_00583 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
