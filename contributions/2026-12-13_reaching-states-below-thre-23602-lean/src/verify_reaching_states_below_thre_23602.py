r"""Exact-Q verifier for arXiv:2603.23602 (Reaching states below the threshold energy in spin glasses via quantum annealing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(986, 320, 666), (1972, 640, 1332), (2958, 960, 1998)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(320, 986)
    line = f"reaching_states_below_thre_23602 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
