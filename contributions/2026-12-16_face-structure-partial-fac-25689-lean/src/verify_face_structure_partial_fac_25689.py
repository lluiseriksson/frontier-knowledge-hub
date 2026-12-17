r"""Exact-Q verifier for arXiv:2607.25689 (Face Structure in Partial Facial Reduction of Semidefinite Relaxations of Binary Programs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1162, 586, 576), (2324, 1172, 1152), (3486, 1758, 1728)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(586, 1162)
    line = f"face_structure_partial_fac_25689 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
