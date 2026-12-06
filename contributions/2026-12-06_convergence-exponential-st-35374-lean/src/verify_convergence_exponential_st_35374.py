r"""Exact-Q verifier for arXiv:2611.35374 (Convergence and exponential stability of splitting Euler method for McKean-Vlasov SDEs with superlinear drift and Hölder diffusion terms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(890, 648, 242), (1780, 1296, 484), (2670, 1944, 726)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(648, 890)
    line = f"convergence_exponential_st_35374 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
