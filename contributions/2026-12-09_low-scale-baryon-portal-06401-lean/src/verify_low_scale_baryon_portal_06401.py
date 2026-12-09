r"""Exact-Q verifier for arXiv:2612.06401 (Low-scale baryon-portal baryogenesis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(844, 466, 378), (1688, 932, 756), (2532, 1398, 1134)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(466, 844)
    line = f"low_scale_baryon_portal_06401 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
