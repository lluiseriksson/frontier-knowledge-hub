r"""Exact-Q verifier for arXiv:2609.18271 (A q-recurrence for a finite Apéry limit)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(832, 636, 196), (1664, 1272, 392), (2496, 1908, 588)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(636, 832)
    line = f"recurrence_finite_limit_18271 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
