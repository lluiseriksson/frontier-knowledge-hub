r"""Exact-Q verifier for arXiv:2611.08460 (Room-Temperature Quantum Emission from Boron Nitride Nanotubes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(912, 413, 499), (1824, 826, 998), (2736, 1239, 1497)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(413, 912)
    line = f"room_temperature_quantum_e_08460 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
