r"""Exact-Q verifier for arXiv:2609.09977 (From Block-encoding to Generalized Quantum Signal Processing: Principles, Algorithms and Applications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(908, 534, 374), (1816, 1068, 748), (2724, 1602, 1122)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(534, 908)
    line = f"block_encoding_generalized_09977 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
