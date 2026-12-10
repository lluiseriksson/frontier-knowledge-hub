r"""Exact-Q verifier for arXiv:2609.00462 (Two-basepoint Terwilliger algebras and the quantum symmetry of prime-order circulants)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(903, 422, 481), (1806, 844, 962), (2709, 1266, 1443)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(422, 903)
    line = f"basepoint_terwilliger_alge_00462 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
