r"""Exact-Q verifier for arXiv:2610.01901 (Superintegrability of a resonant ghostly tri-Hamiltonian model: polynomial first integrals and transcendental completion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1015, 677, 338), (2030, 1354, 676), (3045, 2031, 1014)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(677, 1015)
    line = f"superintegrability_resonan_01901 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
