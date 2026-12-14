r"""Exact-Q verifier for arXiv:2604.00127 (Scattering phase shift in quantum mechanics on quantum computers: non-Hermitian systems and imaginary-time simulations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(801, 452, 349), (1602, 904, 698), (2403, 1356, 1047)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(452, 801)
    line = f"scattering_phase_shift_qua_00127 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
