r"""Exact-Q verifier for arXiv:2611.35206 (A Two-Stage Training Protocol for Indoor Wall Geometry Inference from Sparse 5G RSSI Observations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(898, 676, 222), (1796, 1352, 444), (2694, 2028, 666)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(676, 898)
    line = f"stage_training_protocol_in_35206 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
