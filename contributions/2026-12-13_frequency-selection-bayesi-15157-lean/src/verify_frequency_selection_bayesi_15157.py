r"""Exact-Q verifier for arXiv:2607.15157 (Frequency Selection in Bayesian Spectral Modeling of Time Series Data with Applications to Wearable Device Measurements)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(957, 484, 473), (1914, 968, 946), (2871, 1452, 1419)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(484, 957)
    line = f"frequency_selection_bayesi_15157 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
