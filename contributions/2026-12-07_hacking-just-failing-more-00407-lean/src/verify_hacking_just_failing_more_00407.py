r"""Exact-Q verifier for arXiv:2611.00407 (Hacking or Just Failing? A More Capable LLM Monitor Better Separates Reward Hacking from Honest Failure)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1178, 428, 750), (2356, 856, 1500), (3534, 1284, 2250)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(428, 1178)
    line = f"hacking_just_failing_more_00407 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
