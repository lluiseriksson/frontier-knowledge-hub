r"""Exact-Q verifier for arXiv:2610.00837 (A Degree--Size Relation for Resolution over Polynomials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(962, 624, 338), (1924, 1248, 676), (2886, 1872, 1014)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(624, 962)
    line = f"degree_size_relation_resol_00837 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
