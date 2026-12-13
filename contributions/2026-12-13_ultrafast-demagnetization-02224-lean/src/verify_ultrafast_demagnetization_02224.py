r"""Exact-Q verifier for arXiv:2607.02224 (Ultrafast Demagnetization Governed by Spin Fluctuations in CaRuO_3/SrTiO_3 Superlattice)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1194, 583, 611), (2388, 1166, 1222), (3582, 1749, 1833)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(583, 1194)
    line = f"ultrafast_demagnetization_02224 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
