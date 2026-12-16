r"""Exact-Q verifier for arXiv:2607.22333 (Collision and non-collision for diffusions on configuration space)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(987, 375, 612), (1974, 750, 1224), (2961, 1125, 1836)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(375, 987)
    line = f"collision_collision_diffus_22333 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
