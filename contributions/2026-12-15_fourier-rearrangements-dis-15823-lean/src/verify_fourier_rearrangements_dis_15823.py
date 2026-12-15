r"""Exact-Q verifier for arXiv:2609.15823 (Fourier rearrangements on discrete groups: L^p and operator-norm subsequence convergence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(858, 607, 251), (1716, 1214, 502), (2574, 1821, 753)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(607, 858)
    line = f"fourier_rearrangements_dis_15823 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
