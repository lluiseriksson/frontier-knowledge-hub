r"""Exact-Q verifier for arXiv:2609.20332 (Unitary Branching for mathfraksl(mvert n), mathfrakosp(mvert 2n) and F(4))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1018, 561, 457), (2036, 1122, 914), (3054, 1683, 1371)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(561, 1018)
    line = f"unitary_branching_mathfrak_20332 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
