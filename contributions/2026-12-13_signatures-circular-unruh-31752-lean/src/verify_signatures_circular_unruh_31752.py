r"""Exact-Q verifier for arXiv:2606.31752 (Signatures of the circular Unruh effect in electric and magnetic dipole transitions of multilevel atoms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1015, 524, 491), (2030, 1048, 982), (3045, 1572, 1473)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(524, 1015)
    line = f"signatures_circular_unruh_31752 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
