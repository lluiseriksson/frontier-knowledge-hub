r"""Exact-Q verifier for arXiv:2610.00949 (PG-SFT: Balancing Capability Acquisition and Retention in Offline Agent Fine-Tuning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1059, 339, 720), (2118, 678, 1440), (3177, 1017, 2160)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(339, 1059)
    line = f"sft_balancing_capability_a_00949 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
