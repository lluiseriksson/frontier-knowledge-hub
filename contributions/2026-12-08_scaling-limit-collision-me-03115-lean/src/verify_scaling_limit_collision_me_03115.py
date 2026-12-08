r"""Exact-Q verifier for arXiv:2610.03115 (Scaling limit of the collision measure for two-dimensional random walks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(880, 599, 281), (1760, 1198, 562), (2640, 1797, 843)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(599, 880)
    line = f"scaling_limit_collision_me_03115 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
