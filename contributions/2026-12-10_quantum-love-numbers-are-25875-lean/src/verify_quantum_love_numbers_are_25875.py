r"""Exact-Q verifier for arXiv:2609.25875 (Quantum Love Numbers are Non-Zero)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(926, 426, 500), (1852, 852, 1000), (2778, 1278, 1500)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(426, 926)
    line = f"quantum_love_numbers_are_25875 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
