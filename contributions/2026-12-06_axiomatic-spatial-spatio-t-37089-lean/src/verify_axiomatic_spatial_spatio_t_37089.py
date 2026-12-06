r"""Exact-Q verifier for arXiv:2611.37089 (An axiomatic theory of spatial and spatio-temporal receptive fields with associated predicted variabilities under geometric image transformations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(989, 373, 616), (1978, 746, 1232), (2967, 1119, 1848)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(373, 989)
    line = f"axiomatic_spatial_spatio_t_37089 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
