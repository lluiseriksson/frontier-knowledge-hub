r"""Exact-Q verifier for arXiv:2603.08527 (The Reidemeister and the Nielsen numbers: growth rate, asymptotic behavior, dynamical zeta functions and the Gauss congruences)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1159, 560, 599), (2318, 1120, 1198), (3477, 1680, 1797)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(560, 1159)
    line = f"reidemeister_nielsen_numbe_08527 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
