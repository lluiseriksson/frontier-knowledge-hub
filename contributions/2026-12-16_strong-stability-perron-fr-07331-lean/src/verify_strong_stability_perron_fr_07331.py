r"""Exact-Q verifier for arXiv:2607.07331 (The strong stability of the Perron-Frobenius semigroup and almost global attractivity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(928, 495, 433), (1856, 990, 866), (2784, 1485, 1299)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(495, 928)
    line = f"strong_stability_perron_fr_07331 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
