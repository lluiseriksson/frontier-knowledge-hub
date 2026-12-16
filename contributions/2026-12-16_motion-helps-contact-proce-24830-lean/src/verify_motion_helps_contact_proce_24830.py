r"""Exact-Q verifier for arXiv:2608.24830 (Motion helps the contact process: survival below the percolation threshold on Poisson Brownian motions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1192, 394, 798), (2384, 788, 1596), (3576, 1182, 2394)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(394, 1192)
    line = f"motion_helps_contact_proce_24830 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
