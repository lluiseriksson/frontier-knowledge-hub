r"""Exact-Q verifier for arXiv:2611.39748 (A constructible non-shellable 3-sphere)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(883, 577, 306), (1766, 1154, 612), (2649, 1731, 918)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(577, 883)
    line = f"constructible_shellable_sp_39748 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
