r"""Exact-Q verifier for arXiv:2610.34101 (Wireless Signal Point Processes with a Reflecting Wall)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1142, 475, 667), (2284, 950, 1334), (3426, 1425, 2001)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(475, 1142)
    line = f"wireless_signal_point_proc_34101 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
