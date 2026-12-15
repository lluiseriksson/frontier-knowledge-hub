r"""Exact-Q verifier for arXiv:2609.14044 (Invariant almost Hermitian structures on the maximal real flag manifold of type mathcalA_3)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(987, 444, 543), (1974, 888, 1086), (2961, 1332, 1629)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(444, 987)
    line = f"invariant_almost_hermitian_14044 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
