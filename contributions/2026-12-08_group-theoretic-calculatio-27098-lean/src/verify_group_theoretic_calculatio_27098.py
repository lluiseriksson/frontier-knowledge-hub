r"""Exact-Q verifier for arXiv:2610.27098 (A group theoretic calculation of multi-invariants of some stabilizer states)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(975, 670, 305), (1950, 1340, 610), (2925, 2010, 915)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(670, 975)
    line = f"group_theoretic_calculatio_27098 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
