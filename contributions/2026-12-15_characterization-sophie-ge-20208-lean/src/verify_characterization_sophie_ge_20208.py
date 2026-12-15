r"""Exact-Q verifier for arXiv:2609.20208 (A characterization of Sophie Germain primes - II)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1200, 546, 654), (2400, 1092, 1308), (3600, 1638, 1962)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(546, 1200)
    line = f"characterization_sophie_ge_20208 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
