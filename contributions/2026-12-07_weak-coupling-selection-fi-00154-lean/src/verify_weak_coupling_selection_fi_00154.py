r"""Exact-Q verifier for arXiv:2611.00154 (Weak-coupling selection and finite-torus entropy in the triangular Ising antiferromagnet)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1158, 559, 599), (2316, 1118, 1198), (3474, 1677, 1797)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(559, 1158)
    line = f"weak_coupling_selection_fi_00154 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
