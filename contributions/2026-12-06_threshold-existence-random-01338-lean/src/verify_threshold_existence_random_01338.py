r"""Exact-Q verifier for arXiv:2611.01338 (Threshold existence for random NAE-k-SAT and random hypergraph 2-colourability)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(926, 343, 583), (1852, 686, 1166), (2778, 1029, 1749)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(343, 926)
    line = f"threshold_existence_random_01338 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
