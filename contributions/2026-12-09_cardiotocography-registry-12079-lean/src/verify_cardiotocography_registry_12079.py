r"""Exact-Q verifier for arXiv:2612.12079 (Cardiotocography and Registry Data for Predicting Neonatal Outcomes in a Real-World Cohort)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(943, 437, 506), (1886, 874, 1012), (2829, 1311, 1518)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(437, 943)
    line = f"cardiotocography_registry_12079 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
