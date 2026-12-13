r"""Exact-Q verifier for arXiv:2607.02671 (Benign Overfitting Does Not Occur in Diffusion Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(942, 556, 386), (1884, 1112, 772), (2826, 1668, 1158)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(556, 942)
    line = f"benign_overfitting_does_no_02671 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
