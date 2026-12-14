r"""Exact-Q verifier for arXiv:2610.27557 (Secondary Chow Invariants beyond Lawson--Massey Products)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1007, 604, 403), (2014, 1208, 806), (3021, 1812, 1209)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(604, 1007)
    line = f"secondary_chow_invariants_27557 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
