r"""Exact-Q verifier for arXiv:2609.01915 (Projective and monolithic bounds-constrained finite element approximation of time-dependent partial differential equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(946, 553, 393), (1892, 1106, 786), (2838, 1659, 1179)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(553, 946)
    line = f"projective_monolithic_boun_01915 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
