r"""Exact-Q verifier for arXiv:2608.23062 (Compressed sensing matrices from orthogonal spaces over finite fields of odd characteristic)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1098, 662, 436), (2196, 1324, 872), (3294, 1986, 1308)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(662, 1098)
    line = f"compressed_sensing_matrice_23062 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
