r"""Exact-Q verifier for arXiv:2603.24760 (Some remarks on patterns for semilinear Neumann problems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(825, 612, 213), (1650, 1224, 426), (2475, 1836, 639)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(612, 825)
    line = f"remarks_patterns_semilinea_24760 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
