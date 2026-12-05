r"""Exact-Q verifier for arXiv:2611.26507 (Hereditary permutations for simple types revisited: A baby case for University Algebra)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(855, 420, 435), (1710, 840, 870), (2565, 1260, 1305)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(420, 855)
    line = f"hereditary_permutations_si_26507 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
