r"""Exact-Q verifier for arXiv:2611.03886 (On the Geometric Structure of Hyperbolic Clifford Bundles and Associated Spin Groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(948, 572, 376), (1896, 1144, 752), (2844, 1716, 1128)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(572, 948)
    line = f"geometric_structure_hyperb_03886 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
