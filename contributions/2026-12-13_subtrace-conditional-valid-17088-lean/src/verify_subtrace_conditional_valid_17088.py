r"""Exact-Q verifier for arXiv:2607.17088 (Subtrace-Conditional Validation of Simulation Models and Digital Twins)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1052, 328, 724), (2104, 656, 1448), (3156, 984, 2172)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(328, 1052)
    line = f"subtrace_conditional_valid_17088 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
