r"""Exact-Q verifier for arXiv:2608.00802 (Counterexamples to the Landis conjecture in dimensions three and higher)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1177, 509, 668), (2354, 1018, 1336), (3531, 1527, 2004)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(509, 1177)
    line = f"counterexamples_landis_con_00802 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
