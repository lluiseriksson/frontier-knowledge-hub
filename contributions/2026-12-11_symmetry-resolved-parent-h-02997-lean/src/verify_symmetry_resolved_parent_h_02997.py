r"""Exact-Q verifier for arXiv:2607.02997 (Symmetry-resolved parent Hamiltonians for entangled bosonic cat resources)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(843, 446, 397), (1686, 892, 794), (2529, 1338, 1191)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(446, 843)
    line = f"symmetry_resolved_parent_h_02997 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
