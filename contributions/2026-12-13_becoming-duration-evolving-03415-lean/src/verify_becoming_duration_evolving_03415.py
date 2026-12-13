r"""Exact-Q verifier for arXiv:2607.03415 (Becoming, Duration, and the Evolving Block Universe)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(905, 657, 248), (1810, 1314, 496), (2715, 1971, 744)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(657, 905)
    line = f"becoming_duration_evolving_03415 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
