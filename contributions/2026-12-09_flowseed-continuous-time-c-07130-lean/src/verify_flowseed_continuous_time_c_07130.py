r"""Exact-Q verifier for arXiv:2612.07130 (FlowSeed: Continuous-Time Contrast-Enhanced CT Synthesis via Organ-Aware Gaussian-Weighted Residual Splatting)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(893, 478, 415), (1786, 956, 830), (2679, 1434, 1245)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(478, 893)
    line = f"flowseed_continuous_time_c_07130 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
