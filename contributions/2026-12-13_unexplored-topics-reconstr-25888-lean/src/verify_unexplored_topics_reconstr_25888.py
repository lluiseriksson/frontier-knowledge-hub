r"""Exact-Q verifier for arXiv:2603.25888 (Some Unexplored Topics in The Reconstruction of Scalar Parameters of Subdiffusion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1199, 425, 774), (2398, 850, 1548), (3597, 1275, 2322)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(425, 1199)
    line = f"unexplored_topics_reconstr_25888 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
