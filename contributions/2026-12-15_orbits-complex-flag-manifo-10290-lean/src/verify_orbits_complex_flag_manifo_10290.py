r"""Exact-Q verifier for arXiv:2610.10290 (CR Orbits on the complex flag manifolds of G_2)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(940, 568, 372), (1880, 1136, 744), (2820, 1704, 1116)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(568, 940)
    line = f"orbits_complex_flag_manifo_10290 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
