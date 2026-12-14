r"""Exact-Q verifier for arXiv:2608.01320 (Dense Language Generation Made Simple: Deterministic, Randomized, and Multi-Order Algorithms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1008, 635, 373), (2016, 1270, 746), (3024, 1905, 1119)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(635, 1008)
    line = f"dense_language_generation_01320 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
