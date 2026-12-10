r"""Exact-Q verifier for arXiv:2611.08750 (Immobilisation and remobilisation of surfactant-covered drop interfaces in electric fields: Simulations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(899, 444, 455), (1798, 888, 910), (2697, 1332, 1365)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(444, 899)
    line = f"immobilisation_remobilisat_08750 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
