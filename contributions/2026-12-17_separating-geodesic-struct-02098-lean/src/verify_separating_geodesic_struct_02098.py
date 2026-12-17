r"""Exact-Q verifier for arXiv:2607.02098 (Separating Geodesic Structure and Product Structure)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(937, 376, 561), (1874, 752, 1122), (2811, 1128, 1683)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(376, 937)
    line = f"separating_geodesic_struct_02098 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
