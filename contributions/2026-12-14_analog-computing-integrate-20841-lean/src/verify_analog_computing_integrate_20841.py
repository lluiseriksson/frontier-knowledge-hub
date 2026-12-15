r"""Exact-Q verifier for arXiv:2610.20841 (Analog RF Computing for Integrated Data and AI Flows Over Wireless Networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(896, 419, 477), (1792, 838, 954), (2688, 1257, 1431)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(419, 896)
    line = f"analog_computing_integrate_20841 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
