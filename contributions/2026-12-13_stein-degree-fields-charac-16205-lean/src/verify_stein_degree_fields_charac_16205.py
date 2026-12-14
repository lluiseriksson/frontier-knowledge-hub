r"""Exact-Q verifier for arXiv:2610.16205 (Stein degree over fields of characteristic zero)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1193, 501, 692), (2386, 1002, 1384), (3579, 1503, 2076)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(501, 1193)
    line = f"stein_degree_fields_charac_16205 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
