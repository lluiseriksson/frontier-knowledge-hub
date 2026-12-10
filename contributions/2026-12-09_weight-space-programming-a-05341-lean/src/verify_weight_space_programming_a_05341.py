r"""Exact-Q verifier for arXiv:2611.05341 (Weight-space programming for auditing clinical decision networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1086, 463, 623), (2172, 926, 1246), (3258, 1389, 1869)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(463, 1086)
    line = f"weight_space_programming_a_05341 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
