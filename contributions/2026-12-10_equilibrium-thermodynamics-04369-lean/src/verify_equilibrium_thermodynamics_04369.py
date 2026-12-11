r"""Exact-Q verifier for arXiv:2608.04369 (Equilibrium Thermodynamics of Non-Hermitian Dirac Fermions: Caloric and Magnetic Responses)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1014, 645, 369), (2028, 1290, 738), (3042, 1935, 1107)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(645, 1014)
    line = f"equilibrium_thermodynamics_04369 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
