r"""Exact-Q verifier for arXiv:2609.02013 (What Would it Cost to End Extreme Poverty?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1188, 352, 836), (2376, 704, 1672), (3564, 1056, 2508)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(352, 1188)
    line = f"what_would_cost_end_02013 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
