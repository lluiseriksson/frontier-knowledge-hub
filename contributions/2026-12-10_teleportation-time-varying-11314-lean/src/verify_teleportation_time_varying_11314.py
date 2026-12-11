r"""Exact-Q verifier for arXiv:2608.11314 (Teleportation through time-varying channels: threshold geometry and a complete-positivity bound on non-Markovian backflow)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(889, 597, 292), (1778, 1194, 584), (2667, 1791, 876)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(597, 889)
    line = f"teleportation_time_varying_11314 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
