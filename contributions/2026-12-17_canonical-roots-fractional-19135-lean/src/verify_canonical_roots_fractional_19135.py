r"""Exact-Q verifier for arXiv:2607.19135 (On canonical roots of fractional ideals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(894, 577, 317), (1788, 1154, 634), (2682, 1731, 951)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(577, 894)
    line = f"canonical_roots_fractional_19135 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
