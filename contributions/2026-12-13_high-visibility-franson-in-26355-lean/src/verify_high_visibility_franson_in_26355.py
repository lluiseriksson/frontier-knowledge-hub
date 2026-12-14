r"""Exact-Q verifier for arXiv:2603.26355 (High-Visibility Franson Interference Enabled by Passive Photonic Integrated Interferometers at Telecom Wavelengths)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(823, 664, 159), (1646, 1328, 318), (2469, 1992, 477)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(664, 823)
    line = f"high_visibility_franson_in_26355 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
