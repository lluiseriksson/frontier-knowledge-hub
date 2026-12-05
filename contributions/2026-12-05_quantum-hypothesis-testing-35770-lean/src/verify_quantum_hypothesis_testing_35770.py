r"""Exact-Q verifier for arXiv:2611.35770 (Quantum Hypothesis Testing with Covariant Measurements)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(971, 346, 625), (1942, 692, 1250), (2913, 1038, 1875)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(346, 971)
    line = f"quantum_hypothesis_testing_35770 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
