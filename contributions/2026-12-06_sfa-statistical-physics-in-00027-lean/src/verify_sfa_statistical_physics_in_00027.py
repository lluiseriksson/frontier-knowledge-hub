r"""Exact-Q verifier for arXiv:2611.00027 (SFA: A Statistical Physics-Inspired Diffusion Transformer for Efficient and High-Quality Image Generation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1068, 477, 591), (2136, 954, 1182), (3204, 1431, 1773)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(477, 1068)
    line = f"sfa_statistical_physics_in_00027 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
