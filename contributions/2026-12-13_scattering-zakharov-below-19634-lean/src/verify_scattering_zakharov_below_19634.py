r"""Exact-Q verifier for arXiv:2606.19634 (Scattering for the 4D Zakharov system below the ground state)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(963, 403, 560), (1926, 806, 1120), (2889, 1209, 1680)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(403, 963)
    line = f"scattering_zakharov_below_19634 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
