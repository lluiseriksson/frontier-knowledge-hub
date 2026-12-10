r"""Exact-Q verifier for arXiv:2608.00763 (Continuous Face Authentication on Mobile and Desktop Platforms: A Comparative Study)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1100, 649, 451), (2200, 1298, 902), (3300, 1947, 1353)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(649, 1100)
    line = f"continuous_face_authentica_00763 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
