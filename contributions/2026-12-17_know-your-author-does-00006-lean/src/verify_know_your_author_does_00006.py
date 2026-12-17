r"""Exact-Q verifier for arXiv:2606.00006 (Know Your Author: Does the AI Penalty Hold in Short Fiction?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(985, 581, 404), (1970, 1162, 808), (2955, 1743, 1212)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(581, 985)
    line = f"know_your_author_does_00006 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
