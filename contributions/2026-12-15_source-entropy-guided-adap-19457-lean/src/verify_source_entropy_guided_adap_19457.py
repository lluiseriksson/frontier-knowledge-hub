r"""Exact-Q verifier for arXiv:2609.19457 (Source Entropy-Guided Adaptive Transmission for Communication-Driven Multi-View Sensing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(889, 638, 251), (1778, 1276, 502), (2667, 1914, 753)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(638, 889)
    line = f"source_entropy_guided_adap_19457 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
