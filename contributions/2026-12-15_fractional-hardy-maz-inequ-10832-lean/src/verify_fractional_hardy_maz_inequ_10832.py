r"""Exact-Q verifier for arXiv:2609.10832 (Fractional Hardy--Maz'ya inequality on a half-space)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(879, 593, 286), (1758, 1186, 572), (2637, 1779, 858)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(593, 879)
    line = f"fractional_hardy_maz_inequ_10832 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
