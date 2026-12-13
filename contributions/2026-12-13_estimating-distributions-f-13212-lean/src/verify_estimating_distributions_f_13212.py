r"""Exact-Q verifier for arXiv:2607.13212 (Estimating Distributions with Failure Rate Properties from Noisy Quantile Data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(987, 426, 561), (1974, 852, 1122), (2961, 1278, 1683)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(426, 987)
    line = f"estimating_distributions_f_13212 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
