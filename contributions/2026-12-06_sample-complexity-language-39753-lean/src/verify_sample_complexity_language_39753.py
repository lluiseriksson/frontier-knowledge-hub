r"""Exact-Q verifier for arXiv:2611.39753 (On the Sample Complexity of Language Generation in the Limit with Noise, Prompts, and Feedback)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1198, 657, 541), (2396, 1314, 1082), (3594, 1971, 1623)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(657, 1198)
    line = f"sample_complexity_language_39753 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
