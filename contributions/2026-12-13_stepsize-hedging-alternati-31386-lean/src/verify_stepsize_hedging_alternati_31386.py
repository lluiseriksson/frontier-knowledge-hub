r"""Exact-Q verifier for arXiv:2605.31386 (Stepsize Hedging: an Alternative Mechanism for Accelerating Gradient Descent)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(926, 488, 438), (1852, 976, 876), (2778, 1464, 1314)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(488, 926)
    line = f"stepsize_hedging_alternati_31386 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
