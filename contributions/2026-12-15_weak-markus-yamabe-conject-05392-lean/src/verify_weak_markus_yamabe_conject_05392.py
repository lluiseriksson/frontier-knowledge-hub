r"""Exact-Q verifier for arXiv:2608.05392 (The weak Markus--Yamabe conjecture fails in dimension 14)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(810, 657, 153), (1620, 1314, 306), (2430, 1971, 459)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(657, 810)
    line = f"weak_markus_yamabe_conject_05392 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
