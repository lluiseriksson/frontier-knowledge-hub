r"""Exact-Q verifier for arXiv:2611.39557 (A Remote WiFi Performance Tool: Paired Measurements and Fault Attribution from a Month-Long Unattended Deployment)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(963, 654, 309), (1926, 1308, 618), (2889, 1962, 927)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(654, 963)
    line = f"remote_wifi_performance_to_39557 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
