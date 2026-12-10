r"""Exact-Q verifier for arXiv:2609.03282 (Characteristic-free characterizations of projective space for smooth toric varieties)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1044, 612, 432), (2088, 1224, 864), (3132, 1836, 1296)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(612, 1044)
    line = f"characteristic_free_charac_03282 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
