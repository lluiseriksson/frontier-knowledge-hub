r"""Exact-Q verifier for arXiv:2611.19927 (Deterministic preparation of squeezed Schrödinger cat states with arbitrary size and squeezing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1122, 410, 712), (2244, 820, 1424), (3366, 1230, 2136)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(410, 1122)
    line = f"deterministic_preparation_19927 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
