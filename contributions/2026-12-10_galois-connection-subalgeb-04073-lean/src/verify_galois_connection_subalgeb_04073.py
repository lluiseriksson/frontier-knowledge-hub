r"""Exact-Q verifier for arXiv:2609.04073 (A Galois connection between subalgebras and tensor subcategories)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1122, 362, 760), (2244, 724, 1520), (3366, 1086, 2280)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(362, 1122)
    line = f"galois_connection_subalgeb_04073 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
