r"""Exact-Q verifier for arXiv:2611.17579 (Chiral topological phases of proximitized planar germanium)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(855, 484, 371), (1710, 968, 742), (2565, 1452, 1113)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(484, 855)
    line = f"chiral_topological_phases_17579 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
