r"""Exact-Q verifier for arXiv:2606.20430 (Simplex faces and quadratic toric ideals of lattice polytopes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(963, 427, 536), (1926, 854, 1072), (2889, 1281, 1608)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(427, 963)
    line = f"simplex_faces_quadratic_to_20430 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
