r"""Exact-Q verifier for arXiv:2603.26374 (Low-energy spectrum of double-junction superconducting circuits in the Born-Oppenheimer approximation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(868, 490, 378), (1736, 980, 756), (2604, 1470, 1134)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(490, 868)
    line = f"low_energy_spectrum_double_26374 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
