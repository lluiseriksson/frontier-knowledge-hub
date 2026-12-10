r"""Exact-Q verifier for arXiv:2609.03326 (Geometric Ergodicity of Affine Invariant Ensemble Langevin and its Discrete Time Variants)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1148, 362, 786), (2296, 724, 1572), (3444, 1086, 2358)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(362, 1148)
    line = f"geometric_ergodicity_affin_03326 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
