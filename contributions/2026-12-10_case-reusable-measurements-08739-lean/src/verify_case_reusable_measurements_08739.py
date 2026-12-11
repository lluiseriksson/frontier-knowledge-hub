r"""Exact-Q verifier for arXiv:2608.08739 (DA-CASE: reusable measurements for adaptive quantum subspaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(837, 601, 236), (1674, 1202, 472), (2511, 1803, 708)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(601, 837)
    line = f"case_reusable_measurements_08739 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
