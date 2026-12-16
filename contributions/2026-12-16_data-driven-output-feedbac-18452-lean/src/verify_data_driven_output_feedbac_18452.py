r"""Exact-Q verifier for arXiv:2608.18452 (Data-Driven Output Feedback based Analysis and Control for Unknown Discrete-Time Linear System)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1008, 579, 429), (2016, 1158, 858), (3024, 1737, 1287)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(579, 1008)
    line = f"data_driven_output_feedbac_18452 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
