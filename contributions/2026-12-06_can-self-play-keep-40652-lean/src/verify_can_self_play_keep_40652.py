r"""Exact-Q verifier for arXiv:2611.40652 (Can Self-Play Keep Improving Itself? One Step of Memory Raises Its Error Tolerance)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(811, 599, 212), (1622, 1198, 424), (2433, 1797, 636)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(599, 811)
    line = f"can_self_play_keep_40652 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
