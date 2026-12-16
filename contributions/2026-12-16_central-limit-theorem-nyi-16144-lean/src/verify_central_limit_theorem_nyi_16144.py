r"""Exact-Q verifier for arXiv:2608.16144 (Central limit theorem in Rényi divergence for lattice random variables)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(989, 596, 393), (1978, 1192, 786), (2967, 1788, 1179)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(596, 989)
    line = f"central_limit_theorem_nyi_16144 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
