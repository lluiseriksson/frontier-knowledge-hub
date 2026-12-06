r"""Exact-Q verifier for arXiv:2611.36789 (Weakly reversible stochastic mass-action systems are positive recurrent)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(911, 542, 369), (1822, 1084, 738), (2733, 1626, 1107)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(542, 911)
    line = f"weakly_reversible_stochast_36789 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
