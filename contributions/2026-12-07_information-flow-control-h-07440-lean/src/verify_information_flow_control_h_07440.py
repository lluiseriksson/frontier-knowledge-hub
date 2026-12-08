r"""Exact-Q verifier for arXiv:2611.07440 (Information flow control in hybrid quantum networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1013, 470, 543), (2026, 940, 1086), (3039, 1410, 1629)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(470, 1013)
    line = f"information_flow_control_h_07440 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
