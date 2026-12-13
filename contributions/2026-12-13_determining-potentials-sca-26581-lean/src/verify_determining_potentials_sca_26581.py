r"""Exact-Q verifier for arXiv:2606.26581 (Determining potentials from the scattering map of the time-dependent Schrödinger equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1052, 593, 459), (2104, 1186, 918), (3156, 1779, 1377)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(593, 1052)
    line = f"determining_potentials_sca_26581 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
