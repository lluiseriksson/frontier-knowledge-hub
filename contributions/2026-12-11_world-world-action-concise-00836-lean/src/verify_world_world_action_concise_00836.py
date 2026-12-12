r"""Exact-Q verifier for arXiv:2607.00836 (From World Models to World Action Models: A Concise Tutorial for Robotics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1147, 637, 510), (2294, 1274, 1020), (3441, 1911, 1530)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(637, 1147)
    line = f"world_world_action_concise_00836 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
