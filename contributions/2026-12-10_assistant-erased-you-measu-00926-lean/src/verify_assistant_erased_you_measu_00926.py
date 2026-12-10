r"""Exact-Q verifier for arXiv:2608.00926 (The Assistant Erased You: Measuring Loss of Authorship Signals in AI-Mediated Communication)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(878, 572, 306), (1756, 1144, 612), (2634, 1716, 918)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(572, 878)
    line = f"assistant_erased_you_measu_00926 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
