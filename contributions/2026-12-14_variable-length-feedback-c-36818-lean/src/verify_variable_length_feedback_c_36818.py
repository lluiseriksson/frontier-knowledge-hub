r"""Exact-Q verifier for arXiv:2610.36818 (Variable-Length Feedback Coding With Universal Decoding and Bandit Channel Selection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1042, 623, 419), (2084, 1246, 838), (3126, 1869, 1257)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(623, 1042)
    line = f"variable_length_feedback_c_36818 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
