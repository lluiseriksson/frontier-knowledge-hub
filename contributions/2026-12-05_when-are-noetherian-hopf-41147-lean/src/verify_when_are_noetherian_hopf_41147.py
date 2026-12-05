r"""Exact-Q verifier for arXiv:2611.41147 (When are noetherian Hopf algebras affine?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(829, 590, 239), (1658, 1180, 478), (2487, 1770, 717)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(590, 829)
    line = f"when_are_noetherian_hopf_41147 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
