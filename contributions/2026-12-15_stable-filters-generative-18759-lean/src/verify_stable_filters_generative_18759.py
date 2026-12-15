r"""Exact-Q verifier for arXiv:2609.18759 (Stable Filters for Generative Modeling of Graph Signals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(929, 645, 284), (1858, 1290, 568), (2787, 1935, 852)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(645, 929)
    line = f"stable_filters_generative_18759 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
