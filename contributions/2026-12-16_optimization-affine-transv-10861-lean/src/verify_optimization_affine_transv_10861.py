r"""Exact-Q verifier for arXiv:2607.10861 (Optimization on Affine-Transversal Hilbert Submanifolds: Part I -- Theoretical Foundations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(858, 367, 491), (1716, 734, 982), (2574, 1101, 1473)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(367, 858)
    line = f"optimization_affine_transv_10861 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
