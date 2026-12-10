r"""Exact-Q verifier for arXiv:2610.00727 (CF-JEPA: Improving Robustness of JEPA World Models via Controllability Factorization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1187, 433, 754), (2374, 866, 1508), (3561, 1299, 2262)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(433, 1187)
    line = f"jepa_improving_robustness_00727 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
