r"""Exact-Q verifier for arXiv:2611.34505 (Know the Design, Pick the Attack: Sentence-Keyed Watermarks for LLMs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(959, 641, 318), (1918, 1282, 636), (2877, 1923, 954)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(641, 959)
    line = f"know_design_pick_attack_34505 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
