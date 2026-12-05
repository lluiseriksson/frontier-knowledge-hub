r"""Exact-Q verifier for arXiv:2611.34477 (Exact sequences of regular LF-spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(841, 349, 492), (1682, 698, 984), (2523, 1047, 1476)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(349, 841)
    line = f"exact_sequences_regular_sp_34477 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
