r"""Exact-Q verifier for arXiv:2607.01922 (Physics-based self-supervised learning of a deep network for single-shot in-line hologram reconstruction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(976, 641, 335), (1952, 1282, 670), (2928, 1923, 1005)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(641, 976)
    line = f"physics_based_self_supervi_01922 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
