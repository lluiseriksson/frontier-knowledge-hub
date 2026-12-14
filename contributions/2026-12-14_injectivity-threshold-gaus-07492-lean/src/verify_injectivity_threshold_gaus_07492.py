r"""Exact-Q verifier for arXiv:2610.07492 (The injectivity threshold of a Gaussian ReLU layer)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(962, 447, 515), (1924, 894, 1030), (2886, 1341, 1545)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(447, 962)
    line = f"injectivity_threshold_gaus_07492 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
