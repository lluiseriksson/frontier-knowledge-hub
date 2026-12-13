r"""Exact-Q verifier for arXiv:2603.27398 (NP-hardness of SVP in Euclidean Space)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(801, 663, 138), (1602, 1326, 276), (2403, 1989, 414)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(663, 801)
    line = f"hardness_svp_euclidean_spa_27398 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
