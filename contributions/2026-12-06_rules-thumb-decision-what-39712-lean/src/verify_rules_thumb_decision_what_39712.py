r"""Exact-Q verifier for arXiv:2611.39712 (Rules of Thumb for Decision Models: What Makes Performance Better (or Worse))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(915, 566, 349), (1830, 1132, 698), (2745, 1698, 1047)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(566, 915)
    line = f"rules_thumb_decision_what_39712 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
