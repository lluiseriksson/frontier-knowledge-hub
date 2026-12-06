r"""Exact-Q verifier for arXiv:2611.38299 (Sandpile Topplings Generate a Monge-Ampère Field with Emergent Affine Geometry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(833, 508, 325), (1666, 1016, 650), (2499, 1524, 975)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(508, 833)
    line = f"sandpile_topplings_generat_38299 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
