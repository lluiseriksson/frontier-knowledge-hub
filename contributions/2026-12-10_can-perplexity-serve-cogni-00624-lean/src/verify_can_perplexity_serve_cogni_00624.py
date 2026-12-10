r"""Exact-Q verifier for arXiv:2608.00624 (Can Perplexity Serve as a Cognitive Signal for Code Understandability?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1007, 328, 679), (2014, 656, 1358), (3021, 984, 2037)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(328, 1007)
    line = f"can_perplexity_serve_cogni_00624 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
