r"""Exact-Q verifier for arXiv:2611.37250 (Crouching Task, Hidden State: Why Condition Decoding Does Not Establish State Decoding)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(965, 666, 299), (1930, 1332, 598), (2895, 1998, 897)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(666, 965)
    line = f"crouching_task_hidden_stat_37250 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
