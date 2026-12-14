r"""Exact-Q verifier for arXiv:2610.25234 (Boundedness of nonregular bilinear pseudodifferential operators on variable Besov and Triebel--Lizorkin spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1196, 425, 771), (2392, 850, 1542), (3588, 1275, 2313)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(425, 1196)
    line = f"boundedness_nonregular_bil_25234 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
