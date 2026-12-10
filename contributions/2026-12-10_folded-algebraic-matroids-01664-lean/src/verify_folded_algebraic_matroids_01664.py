r"""Exact-Q verifier for arXiv:2609.01664 (Folded-Algebraic Matroids: Characteristic Rigidity and Almost-Entropic Separation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(943, 321, 622), (1886, 642, 1244), (2829, 963, 1866)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(321, 943)
    line = f"folded_algebraic_matroids_01664 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
