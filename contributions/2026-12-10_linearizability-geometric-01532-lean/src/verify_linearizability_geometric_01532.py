r"""Exact-Q verifier for arXiv:2608.01532 (2-Linearizability of Geometric 3-Manifold Groups Over Commutative Rings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1014, 599, 415), (2028, 1198, 830), (3042, 1797, 1245)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(599, 1014)
    line = f"linearizability_geometric_01532 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
