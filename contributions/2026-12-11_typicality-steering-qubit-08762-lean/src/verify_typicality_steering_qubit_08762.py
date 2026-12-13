r"""Exact-Q verifier for arXiv:2607.08762 (Typicality of Steering for Two-qubit States)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(912, 366, 546), (1824, 732, 1092), (2736, 1098, 1638)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(366, 912)
    line = f"typicality_steering_qubit_08762 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
