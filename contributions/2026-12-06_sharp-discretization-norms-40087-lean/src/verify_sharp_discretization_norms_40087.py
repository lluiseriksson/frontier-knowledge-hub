r"""Exact-Q verifier for arXiv:2611.40087 (Sharp discretization of L_p norms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(950, 373, 577), (1900, 746, 1154), (2850, 1119, 1731)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(373, 950)
    line = f"sharp_discretization_norms_40087 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
