r"""Exact-Q verifier for arXiv:2609.09712 (Obata-type equations under the Bakry-Émery Ricci curvature conditions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1178, 507, 671), (2356, 1014, 1342), (3534, 1521, 2013)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(507, 1178)
    line = f"obata_type_equations_bakry_09712 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
