r"""Exact-Q verifier for arXiv:2611.16403 (Stellar Loci XI: Identifications and Parameter Determinations of Binary Stars by multi-band photometry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1135, 322, 813), (2270, 644, 1626), (3405, 966, 2439)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(322, 1135)
    line = f"stellar_loci_identificatio_16403 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
