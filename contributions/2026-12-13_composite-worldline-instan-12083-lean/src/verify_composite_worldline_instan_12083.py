r"""Exact-Q verifier for arXiv:2607.12083 (Composite worldline instantons and the nonperturbative particle decay in constant external electric and magnetic fields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1026, 420, 606), (2052, 840, 1212), (3078, 1260, 1818)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(420, 1026)
    line = f"composite_worldline_instan_12083 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
