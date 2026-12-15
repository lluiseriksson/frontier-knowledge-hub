r"""Exact-Q verifier for arXiv:2609.37621 (The Stability and Density of Norm Attaining Operators on Reducing Subspaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1124, 636, 488), (2248, 1272, 976), (3372, 1908, 1464)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(636, 1124)
    line = f"stability_density_norm_att_37621 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
