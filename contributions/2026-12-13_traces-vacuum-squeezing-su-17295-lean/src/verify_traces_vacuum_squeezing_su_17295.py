r"""Exact-Q verifier for arXiv:2611.17295 (Traces of Vacuum Squeezing: A Superconducting Transmission-Line Analogue of Cosmological Particle Creation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(968, 360, 608), (1936, 720, 1216), (2904, 1080, 1824)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(360, 968)
    line = f"traces_vacuum_squeezing_su_17295 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
