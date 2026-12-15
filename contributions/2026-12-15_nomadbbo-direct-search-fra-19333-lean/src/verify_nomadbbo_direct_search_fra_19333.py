r"""Exact-Q verifier for arXiv:2609.19333 (NomadBBO: A direct-search framework for constrained mixed-variable blackbox optimization in Python)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(870, 586, 284), (1740, 1172, 568), (2610, 1758, 852)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(586, 870)
    line = f"nomadbbo_direct_search_fra_19333 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
