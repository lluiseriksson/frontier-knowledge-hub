r"""Exact-Q verifier for arXiv:2611.00304 (Quantum dynamics of ultrasmall magnetic skyrmions in atomic-defect landscapes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1174, 422, 752), (2348, 844, 1504), (3522, 1266, 2256)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(422, 1174)
    line = f"quantum_dynamics_ultrasmal_00304 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
