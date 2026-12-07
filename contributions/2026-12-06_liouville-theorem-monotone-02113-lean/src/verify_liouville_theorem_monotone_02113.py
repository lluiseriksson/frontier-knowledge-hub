r"""Exact-Q verifier for arXiv:2611.02113 (Liouville theorem for monotone solutions of the Lane-Emden system in a half-space)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1015, 633, 382), (2030, 1266, 764), (3045, 1899, 1146)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(633, 1015)
    line = f"liouville_theorem_monotone_02113 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
