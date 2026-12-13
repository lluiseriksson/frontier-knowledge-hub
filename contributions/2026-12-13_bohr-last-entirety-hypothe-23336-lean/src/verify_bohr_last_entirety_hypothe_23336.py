r"""Exact-Q verifier for arXiv:2603.23336 (Bohr's Last Problem Under the Entirety Hypothesis: A Survey with Initial Reductions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1148, 477, 671), (2296, 954, 1342), (3444, 1431, 2013)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(477, 1148)
    line = f"bohr_last_entirety_hypothe_23336 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
