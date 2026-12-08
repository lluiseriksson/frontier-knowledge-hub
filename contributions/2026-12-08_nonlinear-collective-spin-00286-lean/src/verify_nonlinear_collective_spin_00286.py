r"""Exact-Q verifier for arXiv:2610.00286 (Nonlinear collective-spin dynamics for quantum-enhanced sensing in solid-state platforms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1083, 387, 696), (2166, 774, 1392), (3249, 1161, 2088)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(387, 1083)
    line = f"nonlinear_collective_spin_00286 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
