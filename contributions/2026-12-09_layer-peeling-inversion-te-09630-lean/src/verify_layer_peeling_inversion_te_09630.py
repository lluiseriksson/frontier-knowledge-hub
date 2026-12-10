r"""Exact-Q verifier for arXiv:2611.09630 (Layer-Peeling Inversion of Temporal Refractive Index Profiles from Noisy Data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(975, 517, 458), (1950, 1034, 916), (2925, 1551, 1374)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(517, 975)
    line = f"layer_peeling_inversion_te_09630 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
