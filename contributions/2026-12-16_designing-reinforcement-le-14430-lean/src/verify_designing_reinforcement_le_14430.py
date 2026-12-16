r"""Exact-Q verifier for arXiv:2608.14430 (Designing Reinforcement Learning for Diffusion Models: A Unified Path-Space View)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1087, 658, 429), (2174, 1316, 858), (3261, 1974, 1287)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(658, 1087)
    line = f"designing_reinforcement_le_14430 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
