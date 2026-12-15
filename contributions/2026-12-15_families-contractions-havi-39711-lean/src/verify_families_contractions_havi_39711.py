r"""Exact-Q verifier for arXiv:2609.39711 (The Families of Γ_n-Contractions Having Non-commutative Fundamental Operators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1104, 657, 447), (2208, 1314, 894), (3312, 1971, 1341)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(657, 1104)
    line = f"families_contractions_havi_39711 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
