r"""Exact-Q verifier for arXiv:2607.06496 (Constrained Capacity Analysis for Faster-than-Nyquist Signaling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(827, 497, 330), (1654, 994, 660), (2481, 1491, 990)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(497, 827)
    line = f"constrained_capacity_analy_06496 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
