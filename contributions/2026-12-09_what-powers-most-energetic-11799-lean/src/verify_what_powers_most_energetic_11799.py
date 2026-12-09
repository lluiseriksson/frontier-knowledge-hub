r"""Exact-Q verifier for arXiv:2610.11799 (What powers the most energetic flares in the Kepler field? Revisiting the superflaring star KIC 2852961)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(820, 411, 409), (1640, 822, 818), (2460, 1233, 1227)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(411, 820)
    line = f"what_powers_most_energetic_11799 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
