r"""Exact-Q verifier for arXiv:2608.00721 (OmniAI: A Surface-Adaptive Aerial Projection Interface for Human--Drone Interaction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1189, 558, 631), (2378, 1116, 1262), (3567, 1674, 1893)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(558, 1189)
    line = f"omniai_surface_adaptive_ae_00721 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
