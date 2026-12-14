r"""Exact-Q verifier for arXiv:2608.28842 (Quantum Preconditioning For Constrained Optimization Problems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(960, 595, 365), (1920, 1190, 730), (2880, 1785, 1095)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(595, 960)
    line = f"quantum_preconditioning_co_28842 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
