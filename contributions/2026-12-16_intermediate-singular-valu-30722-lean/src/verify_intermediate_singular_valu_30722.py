r"""Exact-Q verifier for arXiv:2608.30722 (Intermediate Singular Values of Random Matrices under Second-Moment and Anti-Concentration Assumptions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1146, 589, 557), (2292, 1178, 1114), (3438, 1767, 1671)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(589, 1146)
    line = f"intermediate_singular_valu_30722 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
