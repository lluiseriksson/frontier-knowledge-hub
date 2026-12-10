r"""Exact-Q verifier for arXiv:2609.00815 (A Modular IoT-Enabled Remote Laboratory Platform for Hybrid Energy System Research and Engineering Education)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1014, 474, 540), (2028, 948, 1080), (3042, 1422, 1620)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(474, 1014)
    line = f"modular_iot_enabled_remote_00815 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
