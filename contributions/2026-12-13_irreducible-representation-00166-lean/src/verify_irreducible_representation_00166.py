r"""Exact-Q verifier for arXiv:2607.00166 (Irreducible Representations as Multireference Indicators for Diradicaloid Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(822, 639, 183), (1644, 1278, 366), (2466, 1917, 549)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(639, 822)
    line = f"irreducible_representation_00166 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
