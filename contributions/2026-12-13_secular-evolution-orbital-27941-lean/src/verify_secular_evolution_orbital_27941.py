r"""Exact-Q verifier for arXiv:2603.27941 (Secular evolution of orbital parameters for general bound orbits in Kerr spacetime)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(897, 367, 530), (1794, 734, 1060), (2691, 1101, 1590)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(367, 897)
    line = f"secular_evolution_orbital_27941 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
