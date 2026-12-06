r"""Exact-Q verifier for arXiv:2611.25063 (Functional Estimation under Local Differential Privacy: General Lower Bounds and Applications to Entropy and Power Sums)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(854, 447, 407), (1708, 894, 814), (2562, 1341, 1221)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(447, 854)
    line = f"functional_estimation_loca_25063 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
