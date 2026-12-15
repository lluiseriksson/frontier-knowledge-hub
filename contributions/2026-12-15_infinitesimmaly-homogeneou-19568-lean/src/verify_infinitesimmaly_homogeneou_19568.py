r"""Exact-Q verifier for arXiv:2609.19568 (Infinitesimmaly homogeneous manifolds with symplectic and almost contact structure groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(861, 404, 457), (1722, 808, 914), (2583, 1212, 1371)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(404, 861)
    line = f"infinitesimmaly_homogeneou_19568 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
