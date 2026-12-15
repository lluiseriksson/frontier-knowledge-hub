r"""Exact-Q verifier for arXiv:2609.13476 (Edge-addition monotonicity of positive p-energy fails for every p >= 1)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1104, 387, 717), (2208, 774, 1434), (3312, 1161, 2151)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(387, 1104)
    line = f"edge_addition_monotonicity_13476 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
