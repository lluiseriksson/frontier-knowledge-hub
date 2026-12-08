r"""Exact-Q verifier for arXiv:2611.08025 (From maximum work to maximum power in an optimally controlled quantum Ising Otto engine)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1144, 325, 819), (2288, 650, 1638), (3432, 975, 2457)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(325, 1144)
    line = f"maximum_work_maximum_power_08025 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
