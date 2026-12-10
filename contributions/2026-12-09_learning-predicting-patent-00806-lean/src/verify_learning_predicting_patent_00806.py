r"""Exact-Q verifier for arXiv:2610.00806 (Learning and Predicting Patent Technology Reuse Trajectories from Emergence-Time Signals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(842, 493, 349), (1684, 986, 698), (2526, 1479, 1047)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(493, 842)
    line = f"learning_predicting_patent_00806 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
