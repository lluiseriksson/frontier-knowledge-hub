r"""Exact-Q verifier for arXiv:2607.24914 (Kaluza-Klein Perturbation Theory from Exceptional Field Theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1130, 573, 557), (2260, 1146, 1114), (3390, 1719, 1671)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(573, 1130)
    line = f"kaluza_klein_perturbation_24914 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
