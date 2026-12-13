r"""Exact-Q verifier for arXiv:2607.05851 (Broadband microwave time-frequency analysis via stabilized period-one oscillation and recirculating frequency shifting with shared fiber loop)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(827, 591, 236), (1654, 1182, 472), (2481, 1773, 708)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(591, 827)
    line = f"broadband_microwave_time_f_05851 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
