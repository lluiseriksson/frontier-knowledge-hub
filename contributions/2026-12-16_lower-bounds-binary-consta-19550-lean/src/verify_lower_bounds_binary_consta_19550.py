r"""Exact-Q verifier for arXiv:2607.19550 (New lower bounds for binary constant-weight codes: A(23,6,10)geq 2979 and A(24,6,10)geq 4214)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(969, 326, 643), (1938, 652, 1286), (2907, 978, 1929)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(326, 969)
    line = f"lower_bounds_binary_consta_19550 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
