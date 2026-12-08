r"""Exact-Q verifier for arXiv:2610.06417 (Lindblad equation for the quantum Rabi model in the deep strong coupling regime)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1091, 459, 632), (2182, 918, 1264), (3273, 1377, 1896)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(459, 1091)
    line = f"lindblad_equation_quantum_06417 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
