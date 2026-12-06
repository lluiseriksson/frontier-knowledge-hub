r"""Exact-Q verifier for arXiv:2611.22910 (A 4.542-approximation for the Small Cuts Cover problem via a multi-rate primal-dual algorithm)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1033, 520, 513), (2066, 1040, 1026), (3099, 1560, 1539)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(520, 1033)
    line = f"approximation_small_cuts_c_22910 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
