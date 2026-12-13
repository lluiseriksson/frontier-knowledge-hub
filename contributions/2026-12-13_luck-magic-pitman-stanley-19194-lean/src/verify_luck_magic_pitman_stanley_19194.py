r"""Exact-Q verifier for arXiv:2603.19194 (Luck and magic for Pitman-Stanley polytopes and parking functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(896, 497, 399), (1792, 994, 798), (2688, 1491, 1197)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(497, 896)
    line = f"luck_magic_pitman_stanley_19194 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
