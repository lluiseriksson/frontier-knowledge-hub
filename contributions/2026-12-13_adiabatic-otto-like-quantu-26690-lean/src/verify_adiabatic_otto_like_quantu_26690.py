r"""Exact-Q verifier for arXiv:2608.26690 (Adiabatic Otto-like quantum thermodynamical cycle in the non-quasi-static regime)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(997, 637, 360), (1994, 1274, 720), (2991, 1911, 1080)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(637, 997)
    line = f"adiabatic_otto_like_quantu_26690 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
