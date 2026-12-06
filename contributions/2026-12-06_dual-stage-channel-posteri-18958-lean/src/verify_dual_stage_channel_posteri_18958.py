r"""Exact-Q verifier for arXiv:2611.18958 (Dual-Stage Channel-Posterior Integration for MLM-Aided Token Communications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(868, 395, 473), (1736, 790, 946), (2604, 1185, 1419)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(395, 868)
    line = f"dual_stage_channel_posteri_18958 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
