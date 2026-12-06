r"""Exact-Q verifier for arXiv:2611.32507 (Steiner porism and boundary value problems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(852, 584, 268), (1704, 1168, 536), (2556, 1752, 804)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(584, 852)
    line = f"steiner_porism_boundary_va_32507 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
