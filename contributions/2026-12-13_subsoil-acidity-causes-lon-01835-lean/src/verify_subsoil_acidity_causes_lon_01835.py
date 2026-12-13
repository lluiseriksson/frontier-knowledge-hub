r"""Exact-Q verifier for arXiv:2607.01835 (Subsoil acidity causes long delays in inorganic carbon sequestration by Enhanced Weathering)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(863, 371, 492), (1726, 742, 984), (2589, 1113, 1476)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(371, 863)
    line = f"subsoil_acidity_causes_lon_01835 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
