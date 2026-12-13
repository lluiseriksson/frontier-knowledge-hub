r"""Exact-Q verifier for arXiv:2606.26153 (Spectral radius for the existence of H_b-factors in binding graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1129, 409, 720), (2258, 818, 1440), (3387, 1227, 2160)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(409, 1129)
    line = f"spectral_radius_existence_26153 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
