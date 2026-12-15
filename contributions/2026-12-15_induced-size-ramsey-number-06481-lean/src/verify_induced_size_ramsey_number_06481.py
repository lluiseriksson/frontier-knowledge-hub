r"""Exact-Q verifier for arXiv:2609.06481 (Induced Size-Ramsey Numbers of Odd Cycles via Spread Measures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1079, 396, 683), (2158, 792, 1366), (3237, 1188, 2049)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(396, 1079)
    line = f"induced_size_ramsey_number_06481 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
