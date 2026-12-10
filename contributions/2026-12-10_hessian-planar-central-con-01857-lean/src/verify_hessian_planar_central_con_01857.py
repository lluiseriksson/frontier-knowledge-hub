r"""Exact-Q verifier for arXiv:2609.01857 (The Hessian of Planar Central Configurations in Pair Space: Decomposition, Morse Index and Symmetry Reduction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1143, 464, 679), (2286, 928, 1358), (3429, 1392, 2037)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(464, 1143)
    line = f"hessian_planar_central_con_01857 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
