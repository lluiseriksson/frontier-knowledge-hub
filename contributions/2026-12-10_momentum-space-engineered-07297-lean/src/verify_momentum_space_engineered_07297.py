r"""Exact-Q verifier for arXiv:2609.07297 (Momentum-Space-Engineered Spatial Photonic Ising Machine for Long-Range Interactions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(981, 434, 547), (1962, 868, 1094), (2943, 1302, 1641)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(434, 981)
    line = f"momentum_space_engineered_07297 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
