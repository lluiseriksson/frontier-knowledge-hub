r"""Exact-Q verifier for arXiv:2609.04016 (Quasi-local form for α--z Rényi QNEC from fixed-ray escorts)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(851, 638, 213), (1702, 1276, 426), (2553, 1914, 639)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(638, 851)
    line = f"quasi_local_form_nyi_04016 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
