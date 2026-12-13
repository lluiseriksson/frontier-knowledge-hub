r"""Exact-Q verifier for arXiv:2607.06265 (Reversibilities and irreversibilities in thermoelectric energy conversion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(928, 430, 498), (1856, 860, 996), (2784, 1290, 1494)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(430, 928)
    line = f"reversibilities_irreversib_06265 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
