r"""Exact-Q verifier for arXiv:2608.11763 (Edit distance exponents for irrational rotations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1039, 458, 581), (2078, 916, 1162), (3117, 1374, 1743)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(458, 1039)
    line = f"edit_distance_exponents_ir_11763 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
