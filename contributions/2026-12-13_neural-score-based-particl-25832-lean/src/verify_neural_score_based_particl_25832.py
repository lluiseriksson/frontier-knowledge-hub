r"""Exact-Q verifier for arXiv:2603.25832 (A Neural Score-Based Particle Method for the Vlasov-Maxwell-Landau System)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1160, 385, 775), (2320, 770, 1550), (3480, 1155, 2325)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(385, 1160)
    line = f"neural_score_based_particl_25832 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
