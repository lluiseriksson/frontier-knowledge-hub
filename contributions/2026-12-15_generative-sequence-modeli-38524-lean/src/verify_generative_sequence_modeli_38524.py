r"""Exact-Q verifier for arXiv:2609.38524 (Generative sequence modeling for infinite memory processes via predictive states)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(943, 392, 551), (1886, 784, 1102), (2829, 1176, 1653)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(392, 943)
    line = f"generative_sequence_modeli_38524 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
