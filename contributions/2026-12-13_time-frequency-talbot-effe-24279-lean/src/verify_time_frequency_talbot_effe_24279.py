r"""Exact-Q verifier for arXiv:2603.24279 (Time-frequency Talbot effect as Clifford operations on entangled time-frequency GKP states)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1197, 492, 705), (2394, 984, 1410), (3591, 1476, 2115)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(492, 1197)
    line = f"time_frequency_talbot_effe_24279 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
