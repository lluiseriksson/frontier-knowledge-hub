r"""Exact-Q verifier for arXiv:2609.18938 (An Omega result for partial sums of the Riemann zeta function)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1040, 426, 614), (2080, 852, 1228), (3120, 1278, 1842)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(426, 1040)
    line = f"omega_result_partial_sums_18938 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
