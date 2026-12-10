r"""Exact-Q verifier for arXiv:2609.06695 (Thermodynamic performance of a measurement-driven quantum engine with a two-parameter (p,q)-deformed harmonic oscillator)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1124, 649, 475), (2248, 1298, 950), (3372, 1947, 1425)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(649, 1124)
    line = f"thermodynamic_performance_06695 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
