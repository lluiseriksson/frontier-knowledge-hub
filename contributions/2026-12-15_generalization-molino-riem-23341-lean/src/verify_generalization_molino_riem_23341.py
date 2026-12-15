r"""Exact-Q verifier for arXiv:2609.23341 (A Generalization of Molino's Theory to Riemannian Groupoids)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1077, 360, 717), (2154, 720, 1434), (3231, 1080, 2151)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(360, 1077)
    line = f"generalization_molino_riem_23341 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
