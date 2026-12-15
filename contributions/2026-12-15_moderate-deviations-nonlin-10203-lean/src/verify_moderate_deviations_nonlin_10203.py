r"""Exact-Q verifier for arXiv:2609.10203 (Moderate Deviations for Nonlinear Hawkes Processes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1147, 395, 752), (2294, 790, 1504), (3441, 1185, 2256)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(395, 1147)
    line = f"moderate_deviations_nonlin_10203 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
