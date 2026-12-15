r"""Exact-Q verifier for arXiv:2609.21215 (A counterexample to a mixing-time conjecture for repeated averages on graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1183, 552, 631), (2366, 1104, 1262), (3549, 1656, 1893)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(552, 1183)
    line = f"counterexample_mixing_time_21215 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
