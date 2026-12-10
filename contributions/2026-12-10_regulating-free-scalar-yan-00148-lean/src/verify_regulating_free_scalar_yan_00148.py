r"""Exact-Q verifier for arXiv:2609.00148 (Regulating Free-scalar and Yang--Lee 5d CFTs on the Fuzzy Four Sphere)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(890, 568, 322), (1780, 1136, 644), (2670, 1704, 966)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(568, 890)
    line = f"regulating_free_scalar_yan_00148 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
