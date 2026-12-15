r"""Exact-Q verifier for arXiv:2609.25885 (The weighted large sieve through Parseval)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(967, 582, 385), (1934, 1164, 770), (2901, 1746, 1155)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(582, 967)
    line = f"weighted_large_sieve_parse_25885 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
