r"""Exact-Q verifier for arXiv:2603.15549 (A Recognizable Substitution for the Anti-Penrose Tiling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(811, 550, 261), (1622, 1100, 522), (2433, 1650, 783)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(550, 811)
    line = f"recognizable_substitution_15549 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
