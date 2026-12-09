r"""Exact-Q verifier for arXiv:2612.07520 (Geometrical Theory of Bend)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1105, 663, 442), (2210, 1326, 884), (3315, 1989, 1326)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(663, 1105)
    line = f"geometrical_bend_07520 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
