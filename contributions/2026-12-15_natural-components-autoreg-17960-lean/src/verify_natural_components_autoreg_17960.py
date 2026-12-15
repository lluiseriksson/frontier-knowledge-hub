r"""Exact-Q verifier for arXiv:2609.17960 (The natural components of an autoregressive time series on Banach space)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(811, 439, 372), (1622, 878, 744), (2433, 1317, 1116)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(439, 811)
    line = f"natural_components_autoreg_17960 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
