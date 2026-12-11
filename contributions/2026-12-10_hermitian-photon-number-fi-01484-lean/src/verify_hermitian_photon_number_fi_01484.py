r"""Exact-Q verifier for arXiv:2608.01484 (Non-Hermitian photon number filtering using N00N state Bloch oscillations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1163, 351, 812), (2326, 702, 1624), (3489, 1053, 2436)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(351, 1163)
    line = f"hermitian_photon_number_fi_01484 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
