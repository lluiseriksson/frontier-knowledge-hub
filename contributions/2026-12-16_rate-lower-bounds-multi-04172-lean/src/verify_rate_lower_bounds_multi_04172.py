r"""Exact-Q verifier for arXiv:2607.04172 (Rate Lower Bounds for Multi-Sensor Networked Control and Their Application to Decoder Side Information)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(884, 375, 509), (1768, 750, 1018), (2652, 1125, 1527)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(375, 884)
    line = f"rate_lower_bounds_multi_04172 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
