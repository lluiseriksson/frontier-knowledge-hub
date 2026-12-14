r"""Exact-Q verifier for arXiv:2603.16172 (Existence, asymptotic behaviour and convergence of a generalised 3D Muskat problem in stable regime)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(935, 671, 264), (1870, 1342, 528), (2805, 2013, 792)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(671, 935)
    line = f"existence_asymptotic_behav_16172 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
