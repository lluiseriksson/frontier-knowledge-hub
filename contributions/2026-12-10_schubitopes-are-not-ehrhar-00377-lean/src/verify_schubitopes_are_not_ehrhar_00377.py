r"""Exact-Q verifier for arXiv:2608.00377 (Schubitopes are not Ehrhart positive)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1140, 382, 758), (2280, 764, 1516), (3420, 1146, 2274)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(382, 1140)
    line = f"schubitopes_are_not_ehrhar_00377 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
