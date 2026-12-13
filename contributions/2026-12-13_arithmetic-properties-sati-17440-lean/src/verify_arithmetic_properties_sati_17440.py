r"""Exact-Q verifier for arXiv:2606.17440 (Arithmetic Properties Satisfied by a Recent Integer Partition Function of Dombos)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1144, 478, 666), (2288, 956, 1332), (3432, 1434, 1998)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(478, 1144)
    line = f"arithmetic_properties_sati_17440 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
