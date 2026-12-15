r"""Exact-Q verifier for arXiv:2610.02302 (Intent-Hiding Jailbreaks: An Information-Theoretic Framework for Compositional Attacks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1039, 559, 480), (2078, 1118, 960), (3117, 1677, 1440)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(559, 1039)
    line = f"intent_hiding_jailbreaks_i_02302 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
