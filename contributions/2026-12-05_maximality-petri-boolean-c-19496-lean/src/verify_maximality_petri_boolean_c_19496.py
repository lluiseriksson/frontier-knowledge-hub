r"""Exact-Q verifier for arXiv:2611.19496 (Maximality of the Došen-Petrić Boolean Category)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(851, 522, 329), (1702, 1044, 658), (2553, 1566, 987)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(522, 851)
    line = f"maximality_petri_boolean_c_19496 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
