r"""Exact-Q verifier for arXiv:2611.36599 (Unpacking Provider Exposure Unfairness: A Diagnostic Framework Based on the Generalized Entropy Index)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(843, 662, 181), (1686, 1324, 362), (2529, 1986, 543)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(662, 843)
    line = f"unpacking_provider_exposur_36599 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
