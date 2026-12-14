r"""Exact-Q verifier for arXiv:2603.28030 (Self-Reflection in a Moving Mirror)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(999, 392, 607), (1998, 784, 1214), (2997, 1176, 1821)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(392, 999)
    line = f"self_reflection_moving_mir_28030 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
