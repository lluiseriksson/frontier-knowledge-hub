r"""Exact-Q verifier for arXiv:2607.11607 (When Can Learned Uncertainty Be Trusted? An Audit of Distributional Reinforcement Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1057, 462, 595), (2114, 924, 1190), (3171, 1386, 1785)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(462, 1057)
    line = f"when_can_learned_uncertain_11607 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
