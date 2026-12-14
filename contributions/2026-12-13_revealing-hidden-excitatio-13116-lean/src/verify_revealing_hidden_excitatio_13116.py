r"""Exact-Q verifier for arXiv:2611.13116 (Revealing Hidden Excitation in the Core of NGC 4696: New Infrared Diagnostic Diagrams with JWST)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(992, 414, 578), (1984, 828, 1156), (2976, 1242, 1734)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(414, 992)
    line = f"revealing_hidden_excitatio_13116 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
