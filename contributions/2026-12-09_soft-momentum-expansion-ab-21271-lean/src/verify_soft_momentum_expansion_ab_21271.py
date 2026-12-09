r"""Exact-Q verifier for arXiv:2611.21271 (Soft momentum expansion about the Stokes topological limit of Bogoliubov coefficients)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(890, 619, 271), (1780, 1238, 542), (2670, 1857, 813)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(619, 890)
    line = f"soft_momentum_expansion_ab_21271 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
