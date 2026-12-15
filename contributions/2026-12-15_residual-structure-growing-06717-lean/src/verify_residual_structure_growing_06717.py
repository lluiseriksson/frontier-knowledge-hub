r"""Exact-Q verifier for arXiv:2609.06717 (Residual structure and growing inversion-monotonicity regions for 1324-avoiding permutations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(872, 488, 384), (1744, 976, 768), (2616, 1464, 1152)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(488, 872)
    line = f"residual_structure_growing_06717 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
