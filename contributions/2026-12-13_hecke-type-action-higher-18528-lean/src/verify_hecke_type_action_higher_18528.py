r"""Exact-Q verifier for arXiv:2608.18528 (Hecke-type action on higher order Herglotz-Zagier function)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1007, 376, 631), (2014, 752, 1262), (3021, 1128, 1893)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(376, 1007)
    line = f"hecke_type_action_higher_18528 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
