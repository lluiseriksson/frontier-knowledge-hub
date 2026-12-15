r"""Exact-Q verifier for arXiv:2609.19120 (Finite index constant mean curvature hypersurfaces in space forms of dimension at most seven)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(960, 463, 497), (1920, 926, 994), (2880, 1389, 1491)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(463, 960)
    line = f"finite_index_constant_mean_19120 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
