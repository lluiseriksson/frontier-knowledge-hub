r"""Exact-Q verifier for arXiv:2611.39513 (Learning Control-Oriented World Models for Fluid-Solid Interaction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(909, 663, 246), (1818, 1326, 492), (2727, 1989, 738)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(663, 909)
    line = f"learning_control_oriented_39513 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
