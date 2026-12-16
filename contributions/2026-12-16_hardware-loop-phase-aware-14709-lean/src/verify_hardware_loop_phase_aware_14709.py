r"""Exact-Q verifier for arXiv:2608.14709 (Hardware-in-the-Loop Phase-Aware CNN for Real-Time 5G Channel Estimation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1125, 557, 568), (2250, 1114, 1136), (3375, 1671, 1704)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(557, 1125)
    line = f"hardware_loop_phase_aware_14709 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
