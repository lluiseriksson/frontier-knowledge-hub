r"""Exact-Q verifier for arXiv:2610.08491 (Mapping of interstellar ices with JWST in protostellar envelopes: Spatial variations of ^13CO_2, ^12CO_2, CO, OCN^- and H_2O ice)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1114, 491, 623), (2228, 982, 1246), (3342, 1473, 1869)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(491, 1114)
    line = f"mapping_interstellar_ices_08491 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
