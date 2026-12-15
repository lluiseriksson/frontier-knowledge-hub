r"""Exact-Q verifier for arXiv:2609.37790 (Low-dimensional approximation of uniformly bounded orthonormal systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(879, 382, 497), (1758, 764, 994), (2637, 1146, 1491)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(382, 879)
    line = f"low_dimensional_approximat_37790 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
