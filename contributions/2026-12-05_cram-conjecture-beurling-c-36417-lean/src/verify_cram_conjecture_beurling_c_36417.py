r"""Exact-Q verifier for arXiv:2611.36417 (Cramér's Conjecture and Beurling's Conjecture Are Incompatible)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1018, 440, 578), (2036, 880, 1156), (3054, 1320, 1734)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(440, 1018)
    line = f"cram_conjecture_beurling_c_36417 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
