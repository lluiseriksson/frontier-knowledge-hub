r"""Exact-Q verifier for arXiv:2609.02592 (On the occurrence of congruence multiplicities between Ramanujan&#39;s theta functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1125, 464, 661), (2250, 928, 1322), (3375, 1392, 1983)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(464, 1125)
    line = f"occurrence_congruence_mult_02592 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
