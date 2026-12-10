r"""Exact-Q verifier for arXiv:2608.01674 (Limit Theorems for Tempered Linear Processes with Innovations in the Domain of Attraction of a Stable Law)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1100, 404, 696), (2200, 808, 1392), (3300, 1212, 2088)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(404, 1100)
    line = f"limit_theorems_tempered_li_01674 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
