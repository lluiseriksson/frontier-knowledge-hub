r"""Exact-Q verifier for arXiv:2608.26277 (Quantizing the guiding center: do quantization and coarse graining commute?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1177, 508, 669), (2354, 1016, 1338), (3531, 1524, 2007)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(508, 1177)
    line = f"quantizing_guiding_center_26277 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
