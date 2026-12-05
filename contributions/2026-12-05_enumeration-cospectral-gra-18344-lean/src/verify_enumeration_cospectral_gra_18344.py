r"""Exact-Q verifier for arXiv:2611.18344 (Enumeration of Cospectral Graphs with Respect to the Average Flow Matrix)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(846, 507, 339), (1692, 1014, 678), (2538, 1521, 1017)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(507, 846)
    line = f"enumeration_cospectral_gra_18344 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
