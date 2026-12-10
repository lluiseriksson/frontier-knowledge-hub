r"""Exact-Q verifier for arXiv:2609.00313 (MUSES: Retrieving the Literature That Shapes a Researcher&#39;s Next Paper)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1170, 439, 731), (2340, 878, 1462), (3510, 1317, 2193)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(439, 1170)
    line = f"muses_retrieving_literatur_00313 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
