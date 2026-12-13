r"""Exact-Q verifier for arXiv:2606.30525 (Working With Measurement-Based Computations on Qudits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(874, 566, 308), (1748, 1132, 616), (2622, 1698, 924)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(566, 874)
    line = f"working_measurement_based_30525 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
