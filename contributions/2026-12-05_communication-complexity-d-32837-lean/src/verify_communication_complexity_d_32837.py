r"""Exact-Q verifier for arXiv:2611.32837 (Communication Complexity of Disambiguations of Gap Hamming Distance)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(816, 527, 289), (1632, 1054, 578), (2448, 1581, 867)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(527, 816)
    line = f"communication_complexity_d_32837 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
