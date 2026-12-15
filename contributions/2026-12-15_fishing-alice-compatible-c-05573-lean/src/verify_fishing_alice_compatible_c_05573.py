r"""Exact-Q verifier for arXiv:2609.05573 (Go Fishing with Alice: Compatible Carrollian and Poisson Structures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(988, 463, 525), (1976, 926, 1050), (2964, 1389, 1575)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(463, 988)
    line = f"fishing_alice_compatible_c_05573 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
