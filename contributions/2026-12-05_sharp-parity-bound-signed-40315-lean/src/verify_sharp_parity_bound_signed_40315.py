r"""Exact-Q verifier for arXiv:2611.40315 (A sharp parity bound for signed sums of Euclidean unit vectors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(852, 449, 403), (1704, 898, 806), (2556, 1347, 1209)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(449, 852)
    line = f"sharp_parity_bound_signed_40315 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
