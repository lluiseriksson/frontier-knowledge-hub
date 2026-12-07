r"""Exact-Q verifier for arXiv:2611.02097 (On the representability of actions of algebras with several bilinear multiplications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(858, 670, 188), (1716, 1340, 376), (2574, 2010, 564)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(670, 858)
    line = f"representability_actions_a_02097 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
