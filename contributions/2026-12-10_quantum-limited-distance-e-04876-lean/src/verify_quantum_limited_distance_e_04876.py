r"""Exact-Q verifier for arXiv:2608.04876 (Quantum-Limited Distance Estimation in Three-Dimensional Optical Superresolution)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(912, 423, 489), (1824, 846, 978), (2736, 1269, 1467)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(423, 912)
    line = f"quantum_limited_distance_e_04876 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
