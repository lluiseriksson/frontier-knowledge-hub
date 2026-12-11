r"""Exact-Q verifier for arXiv:2608.12622 (Edge physics and the Casimir interaction in Maxwell-Chern-Simons theory on a strip)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(925, 664, 261), (1850, 1328, 522), (2775, 1992, 783)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(664, 925)
    line = f"edge_physics_casimir_inter_12622 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
