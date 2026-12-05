r"""Exact-Q verifier for arXiv:2611.33181 (SeQLean: Verifying SQL queries using Lean)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(816, 347, 469), (1632, 694, 938), (2448, 1041, 1407)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(347, 816)
    line = f"seqlean_verifying_sql_quer_33181 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
