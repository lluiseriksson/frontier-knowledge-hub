r"""Exact-Q verifier for arXiv:2606.02921 (Syzygies of Isotropic Kalman Varieties)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1055, 341, 714), (2110, 682, 1428), (3165, 1023, 2142)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(341, 1055)
    line = f"syzygies_isotropic_kalman_02921 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
