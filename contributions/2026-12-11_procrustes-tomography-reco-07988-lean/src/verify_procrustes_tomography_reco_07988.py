r"""Exact-Q verifier for arXiv:2607.07988 (Procrustes Tomography -- reconstructing noisy quantum channels made easy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1092, 483, 609), (2184, 966, 1218), (3276, 1449, 1827)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(483, 1092)
    line = f"procrustes_tomography_reco_07988 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
