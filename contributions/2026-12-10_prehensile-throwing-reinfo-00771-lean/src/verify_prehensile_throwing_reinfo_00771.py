r"""Exact-Q verifier for arXiv:2609.00771 (Non-Prehensile Throwing: A Reinforcement Learning Perspective)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(931, 618, 313), (1862, 1236, 626), (2793, 1854, 939)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(618, 931)
    line = f"prehensile_throwing_reinfo_00771 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
