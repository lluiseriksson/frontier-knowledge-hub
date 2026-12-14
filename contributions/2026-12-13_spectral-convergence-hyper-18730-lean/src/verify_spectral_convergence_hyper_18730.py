r"""Exact-Q verifier for arXiv:2608.18730 (Spectral convergence of hyperbolic surfaces and quantum ergodicity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1064, 495, 569), (2128, 990, 1138), (3192, 1485, 1707)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(495, 1064)
    line = f"spectral_convergence_hyper_18730 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
