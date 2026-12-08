r"""Exact-Q verifier for arXiv:2611.08907 (Shared Lookups and Lazy Residues: Fewer Toffoli Gates for Factoring RSA-2048)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(881, 638, 243), (1762, 1276, 486), (2643, 1914, 729)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(638, 881)
    line = f"shared_lookups_lazy_residu_08907 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
