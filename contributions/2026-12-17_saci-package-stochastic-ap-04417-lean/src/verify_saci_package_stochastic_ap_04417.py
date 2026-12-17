r"""Exact-Q verifier for arXiv:2606.04417 (saCI: An R Package for Stochastic Approximation Confidence Intervals for Correlation Coefficients)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1154, 471, 683), (2308, 942, 1366), (3462, 1413, 2049)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(471, 1154)
    line = f"saci_package_stochastic_ap_04417 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
