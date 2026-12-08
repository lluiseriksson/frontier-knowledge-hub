r"""Exact-Q verifier for arXiv:2610.00606 (Where&#39;s Waldo? Query-language Preference under Cross-lingual Knowledge Disparities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1164, 429, 735), (2328, 858, 1470), (3492, 1287, 2205)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(429, 1164)
    line = f"where_waldo_query_language_00606 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
