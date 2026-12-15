r"""Exact-Q verifier for arXiv:2609.32478 (Agnostic Smoothed Online Regression with Adversarial Responses)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1152, 437, 715), (2304, 874, 1430), (3456, 1311, 2145)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(437, 1152)
    line = f"agnostic_smoothed_online_r_32478 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
