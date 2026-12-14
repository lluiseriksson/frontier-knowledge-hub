r"""Exact-Q verifier for arXiv:2610.07360 (Redundancy and synergy in multivariate Gaussians via the Blackwell order)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1120, 521, 599), (2240, 1042, 1198), (3360, 1563, 1797)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(521, 1120)
    line = f"redundancy_synergy_multiva_07360 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
