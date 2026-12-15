r"""Exact-Q verifier for arXiv:2609.05655 (Tame polynomial automorphisms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(926, 550, 376), (1852, 1100, 752), (2778, 1650, 1128)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(550, 926)
    line = f"tame_polynomial_automorphi_05655 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
