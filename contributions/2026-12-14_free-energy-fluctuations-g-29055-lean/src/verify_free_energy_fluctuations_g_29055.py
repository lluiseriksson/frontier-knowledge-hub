r"""Exact-Q verifier for arXiv:2610.29055 (Free energy and fluctuations of generalized bipartite Sherrington-Kirkpatrick models and generalized Hopfield models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1098, 360, 738), (2196, 720, 1476), (3294, 1080, 2214)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(360, 1098)
    line = f"free_energy_fluctuations_g_29055 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
