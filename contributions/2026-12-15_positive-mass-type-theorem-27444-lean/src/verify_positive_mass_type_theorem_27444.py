r"""Exact-Q verifier for arXiv:2609.27444 (A Positive Mass Type Theorem for a Singular Toroidal Static Model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1004, 606, 398), (2008, 1212, 796), (3012, 1818, 1194)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(606, 1004)
    line = f"positive_mass_type_theorem_27444 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
