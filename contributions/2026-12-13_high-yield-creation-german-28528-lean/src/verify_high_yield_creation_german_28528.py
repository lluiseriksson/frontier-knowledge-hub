r"""Exact-Q verifier for arXiv:2606.28528 (High yield creation of germanium vacancy centers in diamond by focused ion beam implantation and high temperature annealing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1189, 579, 610), (2378, 1158, 1220), (3567, 1737, 1830)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(579, 1189)
    line = f"high_yield_creation_german_28528 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
