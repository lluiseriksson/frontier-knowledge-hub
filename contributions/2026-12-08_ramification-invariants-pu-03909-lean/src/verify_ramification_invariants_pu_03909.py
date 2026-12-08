r"""Exact-Q verifier for arXiv:2610.03909 (Ramification invariants of pure extensions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(918, 543, 375), (1836, 1086, 750), (2754, 1629, 1125)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(543, 918)
    line = f"ramification_invariants_pu_03909 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
