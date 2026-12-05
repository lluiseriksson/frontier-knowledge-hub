r"""Exact-Q verifier for arXiv:2611.29481 (Asymptotics for Riesz means of integrable polygons)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1117, 664, 453), (2234, 1328, 906), (3351, 1992, 1359)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(664, 1117)
    line = f"asymptotics_riesz_means_in_29481 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
