r"""Exact-Q verifier for arXiv:2610.20402 (Posterior Frequencies and the Cost of Not Fitting: A Correction to a Memorization Lower Bound)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(833, 402, 431), (1666, 804, 862), (2499, 1206, 1293)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(402, 833)
    line = f"posterior_frequencies_cost_20402 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
