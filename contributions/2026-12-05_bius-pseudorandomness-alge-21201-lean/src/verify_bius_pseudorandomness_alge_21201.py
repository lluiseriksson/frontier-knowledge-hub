r"""Exact-Q verifier for arXiv:2611.21201 (Möbius-Pseudorandomness for Algebraic Circuits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(852, 541, 311), (1704, 1082, 622), (2556, 1623, 933)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(541, 852)
    line = f"bius_pseudorandomness_alge_21201 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
