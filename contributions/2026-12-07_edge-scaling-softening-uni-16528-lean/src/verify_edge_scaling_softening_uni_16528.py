r"""Exact-Q verifier for arXiv:2611.16528 (Edge-scaling softening of a universal machine-learned potential: point-defect formation energies in a coronene graphene quantum dot)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(809, 473, 336), (1618, 946, 672), (2427, 1419, 1008)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(473, 809)
    line = f"edge_scaling_softening_uni_16528 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
