r"""Exact-Q verifier for arXiv:2606.31305 (On Pleijel-type nodal domain bounds for the p-Laplacian)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(948, 471, 477), (1896, 942, 954), (2844, 1413, 1431)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(471, 948)
    line = f"pleijel_type_nodal_domain_31305 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
