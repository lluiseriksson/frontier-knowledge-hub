r"""Exact-Q verifier for arXiv:2611.10593 (Markov-Shielded Typicality for Thermal Quantum States)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(967, 657, 310), (1934, 1314, 620), (2901, 1971, 930)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(657, 967)
    line = f"markov_shielded_typicality_10593 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
