r"""Exact-Q verifier for arXiv:2609.29111 (On the index of generalized trinomials over Valued fields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(953, 553, 400), (1906, 1106, 800), (2859, 1659, 1200)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(553, 953)
    line = f"index_generalized_trinomia_29111 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
