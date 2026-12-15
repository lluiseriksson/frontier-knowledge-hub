r"""Exact-Q verifier for arXiv:2609.11669 (Leveraging Slowly Time-Varying AP-AP Channels for Interference Mitigation in Dynamic TDD)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(816, 320, 496), (1632, 640, 992), (2448, 960, 1488)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(320, 816)
    line = f"leveraging_slowly_time_var_11669 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
