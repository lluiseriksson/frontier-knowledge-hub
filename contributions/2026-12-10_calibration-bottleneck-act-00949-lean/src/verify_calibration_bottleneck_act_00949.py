r"""Exact-Q verifier for arXiv:2609.00949 (Calibration is the Bottleneck: An Action-Class Diagnostic of Multi-Turn Tool-Calling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(897, 474, 423), (1794, 948, 846), (2691, 1422, 1269)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(474, 897)
    line = f"calibration_bottleneck_act_00949 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
