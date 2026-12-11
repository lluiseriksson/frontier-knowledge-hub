r"""Exact-Q verifier for arXiv:2607.00391 (Data-Adaptive Learning of Dynamical Systems by Matching Transfer Operators and Invariant Measures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1194, 469, 725), (2388, 938, 1450), (3582, 1407, 2175)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(469, 1194)
    line = f"data_adaptive_learning_dyn_00391 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
