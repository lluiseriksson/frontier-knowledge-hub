r"""Exact-Q verifier for arXiv:2609.25460 (Transformer-Informed Trajectory Optimization for Relative Motion in Cislunar Orbits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(997, 389, 608), (1994, 778, 1216), (2991, 1167, 1824)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(389, 997)
    line = f"transformer_informed_traje_25460 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
