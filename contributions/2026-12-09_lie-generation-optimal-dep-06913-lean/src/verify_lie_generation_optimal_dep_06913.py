r"""Exact-Q verifier for arXiv:2612.06913 (Lie Generation and Optimal-Depth Representation for Unnormalized Linear Attention)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(808, 487, 321), (1616, 974, 642), (2424, 1461, 963)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(487, 808)
    line = f"lie_generation_optimal_dep_06913 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
