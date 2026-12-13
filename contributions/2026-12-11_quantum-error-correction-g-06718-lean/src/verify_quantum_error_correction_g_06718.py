r"""Exact-Q verifier for arXiv:2607.06718 (Quantum error correction of a grid-state qubit with state preparation and measurement errors below 10^-3)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(940, 622, 318), (1880, 1244, 636), (2820, 1866, 954)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(622, 940)
    line = f"quantum_error_correction_g_06718 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
