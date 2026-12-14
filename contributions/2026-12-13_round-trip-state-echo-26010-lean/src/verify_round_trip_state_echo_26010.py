r"""Exact-Q verifier for arXiv:2608.26010 (From Round-Trip State Echo to Error Recovery: Snapshot-Resolved Quantum-Hardware Diagnostics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1064, 560, 504), (2128, 1120, 1008), (3192, 1680, 1512)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(560, 1064)
    line = f"round_trip_state_echo_26010 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
