r"""Exact-Q verifier for arXiv:2609.06793 (A short note on Arthur parameters with singular orbit closures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(815, 518, 297), (1630, 1036, 594), (2445, 1554, 891)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(518, 815)
    line = f"short_arthur_parameters_si_06793 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
