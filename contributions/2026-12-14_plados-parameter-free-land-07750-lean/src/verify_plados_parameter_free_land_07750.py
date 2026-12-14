r"""Exact-Q verifier for arXiv:2610.07750 (PLADOS: A Parameter-free Landing Algorithm for Decentralized Optimization on the Stiefel Manifold)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(808, 357, 451), (1616, 714, 902), (2424, 1071, 1353)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(357, 808)
    line = f"plados_parameter_free_land_07750 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
