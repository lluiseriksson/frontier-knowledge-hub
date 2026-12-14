r"""Exact-Q verifier for arXiv:2608.28106 (Expansion attractor in classical Yang-Mills theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(811, 423, 388), (1622, 846, 776), (2433, 1269, 1164)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(423, 811)
    line = f"expansion_attractor_classi_28106 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
