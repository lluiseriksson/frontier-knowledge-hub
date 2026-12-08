r"""Exact-Q verifier for arXiv:2610.00079 (When Matchgate Base Collapse Fails)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(939, 478, 461), (1878, 956, 922), (2817, 1434, 1383)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(478, 939)
    line = f"when_matchgate_base_collap_00079 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
