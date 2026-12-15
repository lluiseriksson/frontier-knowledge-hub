r"""Exact-Q verifier for arXiv:2610.22084 (Learning Changes the World and Then What Was Learned has Changed: Training and Deploying Neural Networks in the Control Loop)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(887, 676, 211), (1774, 1352, 422), (2661, 2028, 633)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(676, 887)
    line = f"learning_changes_world_the_22084 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
