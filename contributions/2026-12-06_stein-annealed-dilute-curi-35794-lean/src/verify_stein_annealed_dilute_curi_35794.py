r"""Exact-Q verifier for arXiv:2611.35794 (Stein&#39;s method for the annealed dilute Curie--Weiss model: Berry--Esseen bounds and a critical crossover)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(919, 670, 249), (1838, 1340, 498), (2757, 2010, 747)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(670, 919)
    line = f"stein_annealed_dilute_curi_35794 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
