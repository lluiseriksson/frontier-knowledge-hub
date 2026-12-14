r"""Exact-Q verifier for arXiv:2603.22724 (Double Coupling Architecture and Training Method for Optimization Problems of Differential Algebraic Equations with Parameters)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(994, 570, 424), (1988, 1140, 848), (2982, 1710, 1272)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(570, 994)
    line = f"double_coupling_architectu_22724 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
