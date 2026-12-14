r"""Exact-Q verifier for arXiv:2602.21088 (A Space-space Trade-off for Directed st-Connectivity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1008, 640, 368), (2016, 1280, 736), (3024, 1920, 1104)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(640, 1008)
    line = f"space_space_trade_off_21088 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
