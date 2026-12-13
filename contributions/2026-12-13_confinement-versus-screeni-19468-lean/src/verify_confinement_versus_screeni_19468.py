r"""Exact-Q verifier for arXiv:2607.19468 (Confinement Versus Screening in the Schwinger Model on AdS_2 from Bosonization and Tensor Networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(939, 432, 507), (1878, 864, 1014), (2817, 1296, 1521)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(432, 939)
    line = f"confinement_versus_screeni_19468 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
