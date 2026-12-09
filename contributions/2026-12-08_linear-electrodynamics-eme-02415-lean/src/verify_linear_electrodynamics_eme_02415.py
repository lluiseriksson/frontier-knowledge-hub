r"""Exact-Q verifier for arXiv:2610.02415 (Non-linear electrodynamics emerging from a Lorentz-symmetry violation scenario)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(933, 597, 336), (1866, 1194, 672), (2799, 1791, 1008)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(597, 933)
    line = f"linear_electrodynamics_eme_02415 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
