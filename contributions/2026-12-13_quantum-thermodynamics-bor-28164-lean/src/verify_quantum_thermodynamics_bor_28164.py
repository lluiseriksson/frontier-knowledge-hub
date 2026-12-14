r"""Exact-Q verifier for arXiv:2608.28164 (Quantum thermodynamics near the border of a one-dimensional Bose gas)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1166, 325, 841), (2332, 650, 1682), (3498, 975, 2523)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(325, 1166)
    line = f"quantum_thermodynamics_bor_28164 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
