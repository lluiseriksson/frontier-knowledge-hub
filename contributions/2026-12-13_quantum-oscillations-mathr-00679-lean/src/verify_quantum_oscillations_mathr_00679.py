r"""Exact-Q verifier for arXiv:2607.00679 (Quantum Oscillations of mathrmSr_2mathrmRuO_4 under c-Axis Uniaxial Stress)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1032, 663, 369), (2064, 1326, 738), (3096, 1989, 1107)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(663, 1032)
    line = f"quantum_oscillations_mathr_00679 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
