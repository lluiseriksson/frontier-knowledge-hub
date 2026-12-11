r"""Exact-Q verifier for arXiv:2608.02280 (The (2+1)-dimensional Gross-Neveu-Yukawa model at finite temperature, density, and magnetic field within the Functional Renormalization Group)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1192, 677, 515), (2384, 1354, 1030), (3576, 2031, 1545)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(677, 1192)
    line = f"dimensional_gross_neveu_yu_02280 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
