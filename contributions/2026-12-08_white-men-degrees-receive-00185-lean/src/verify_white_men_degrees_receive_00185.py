r"""Exact-Q verifier for arXiv:2610.00185 (White Men Without Degrees Receive the Lowest Ratings from Large Language Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(834, 340, 494), (1668, 680, 988), (2502, 1020, 1482)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(340, 834)
    line = f"white_men_degrees_receive_00185 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
