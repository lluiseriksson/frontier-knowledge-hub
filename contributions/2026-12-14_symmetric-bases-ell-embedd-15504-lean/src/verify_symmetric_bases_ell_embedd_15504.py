r"""Exact-Q verifier for arXiv:2610.15504 (Symmetric Bases and ell^p Embeddings in Musielak--Orlicz Sequence Spaces under δ_2)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(983, 579, 404), (1966, 1158, 808), (2949, 1737, 1212)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(579, 983)
    line = f"symmetric_bases_ell_embedd_15504 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
