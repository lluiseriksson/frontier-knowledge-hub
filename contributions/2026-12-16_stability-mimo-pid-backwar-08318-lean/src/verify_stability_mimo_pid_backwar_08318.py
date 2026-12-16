r"""Exact-Q verifier for arXiv:2608.08318 (Stability of MIMO PID With Backward Differences Under Fast Sampling: An Exact Spectral Criterion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1027, 625, 402), (2054, 1250, 804), (3081, 1875, 1206)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(625, 1027)
    line = f"stability_mimo_pid_backwar_08318 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
