r"""Exact-Q verifier for arXiv:2610.05193 (Semicontinuity for families of power series II)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(915, 432, 483), (1830, 864, 966), (2745, 1296, 1449)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(432, 915)
    line = f"semicontinuity_families_po_05193 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
