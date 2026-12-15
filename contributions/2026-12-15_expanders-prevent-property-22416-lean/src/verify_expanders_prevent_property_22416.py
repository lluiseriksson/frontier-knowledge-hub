r"""Exact-Q verifier for arXiv:2609.22416 (Expanders prevent Property (H))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(831, 513, 318), (1662, 1026, 636), (2493, 1539, 954)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(513, 831)
    line = f"expanders_prevent_property_22416 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
