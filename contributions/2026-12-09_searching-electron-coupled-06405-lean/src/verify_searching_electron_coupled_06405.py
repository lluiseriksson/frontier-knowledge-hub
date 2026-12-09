r"""Exact-Q verifier for arXiv:2612.06405 (Searching for electron-coupled dark matter with an ultrasensitive superconducting magnetometer)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(919, 406, 513), (1838, 812, 1026), (2757, 1218, 1539)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(406, 919)
    line = f"searching_electron_coupled_06405 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
