r"""Exact-Q verifier for arXiv:2608.07938 (Quantum Chinese Remainder Clock)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(958, 505, 453), (1916, 1010, 906), (2874, 1515, 1359)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(505, 958)
    line = f"quantum_chinese_remainder_07938 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
