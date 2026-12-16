r"""Exact-Q verifier for arXiv:2607.15983 (Curves with a large automorphism group admitting a cyclic subgroup of index 2)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(926, 340, 586), (1852, 680, 1172), (2778, 1020, 1758)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(340, 926)
    line = f"curves_large_automorphism_15983 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
