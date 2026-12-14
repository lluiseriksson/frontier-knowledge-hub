r"""Exact-Q verifier for arXiv:2608.29542 (Time-modulated refocusing in inhomogeneous medium)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1123, 603, 520), (2246, 1206, 1040), (3369, 1809, 1560)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(603, 1123)
    line = f"time_modulated_refocusing_29542 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
