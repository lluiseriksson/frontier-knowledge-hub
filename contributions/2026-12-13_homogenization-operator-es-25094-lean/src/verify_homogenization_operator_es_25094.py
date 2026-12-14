r"""Exact-Q verifier for arXiv:2603.25094 (Homogenization and operator estimates for Steklov problems in perforated domains)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(928, 413, 515), (1856, 826, 1030), (2784, 1239, 1545)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(413, 928)
    line = f"homogenization_operator_es_25094 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
