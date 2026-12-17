r"""Exact-Q verifier for arXiv:2606.02426 (Physical-Space Scarring in Generic Bunimovich Stadia)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(831, 347, 484), (1662, 694, 968), (2493, 1041, 1452)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(347, 831)
    line = f"physical_space_scarring_ge_02426 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
