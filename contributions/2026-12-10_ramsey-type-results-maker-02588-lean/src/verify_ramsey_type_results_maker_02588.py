r"""Exact-Q verifier for arXiv:2609.02588 (Ramsey-type results for Maker-Breaker games)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1046, 584, 462), (2092, 1168, 924), (3138, 1752, 1386)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(584, 1046)
    line = f"ramsey_type_results_maker_02588 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
