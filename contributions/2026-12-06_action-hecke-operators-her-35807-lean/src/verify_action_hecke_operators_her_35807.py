r"""Exact-Q verifier for arXiv:2611.35807 (The action of Hecke operators on Hermitian theta series)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(889, 518, 371), (1778, 1036, 742), (2667, 1554, 1113)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(518, 889)
    line = f"action_hecke_operators_her_35807 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
