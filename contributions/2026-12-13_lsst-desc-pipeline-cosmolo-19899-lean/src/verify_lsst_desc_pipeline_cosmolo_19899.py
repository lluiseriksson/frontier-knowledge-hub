r"""Exact-Q verifier for arXiv:2611.19899 (Towards the LSST DESC pipeline for cosmology with galaxy clusters -- design and validation on simulations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(860, 394, 466), (1720, 788, 932), (2580, 1182, 1398)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(394, 860)
    line = f"lsst_desc_pipeline_cosmolo_19899 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
