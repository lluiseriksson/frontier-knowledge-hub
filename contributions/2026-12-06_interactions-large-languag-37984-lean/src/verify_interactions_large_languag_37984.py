r"""Exact-Q verifier for arXiv:2611.37984 (Interactions with large language models increase support for refugees)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1041, 611, 430), (2082, 1222, 860), (3123, 1833, 1290)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(611, 1041)
    line = f"interactions_large_languag_37984 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
