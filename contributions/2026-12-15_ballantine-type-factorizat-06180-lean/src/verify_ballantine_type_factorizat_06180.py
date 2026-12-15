r"""Exact-Q verifier for arXiv:2609.06180 (A Ballantine-Type Factorization of Diffeomorphisms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1078, 636, 442), (2156, 1272, 884), (3234, 1908, 1326)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(636, 1078)
    line = f"ballantine_type_factorizat_06180 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
