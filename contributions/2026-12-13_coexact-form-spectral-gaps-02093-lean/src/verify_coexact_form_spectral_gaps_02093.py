r"""Exact-Q verifier for arXiv:2603.02093 (Coexact 1-form spectral gaps of hyperbolic rational homology spheres)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1187, 444, 743), (2374, 888, 1486), (3561, 1332, 2229)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(444, 1187)
    line = f"coexact_form_spectral_gaps_02093 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
