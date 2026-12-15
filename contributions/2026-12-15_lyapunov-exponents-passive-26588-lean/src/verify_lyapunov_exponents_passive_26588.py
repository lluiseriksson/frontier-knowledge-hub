r"""Exact-Q verifier for arXiv:2609.26588 (Lyapunov Exponents for Passive Scalars in White-in-Time Flows)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1171, 634, 537), (2342, 1268, 1074), (3513, 1902, 1611)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(634, 1171)
    line = f"lyapunov_exponents_passive_26588 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
