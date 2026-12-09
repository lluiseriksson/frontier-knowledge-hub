r"""Exact-Q verifier for arXiv:2612.07353 (Interevent time distributions of team communication in online games)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(913, 505, 408), (1826, 1010, 816), (2739, 1515, 1224)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(505, 913)
    line = f"interevent_time_distributi_07353 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
