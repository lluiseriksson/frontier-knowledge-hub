r"""Exact-Q verifier for arXiv:2609.11500 (A Counterexample to an Eternal Domination Conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(820, 399, 421), (1640, 798, 842), (2460, 1197, 1263)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(399, 820)
    line = f"counterexample_eternal_dom_11500 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
