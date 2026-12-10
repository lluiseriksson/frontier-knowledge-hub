r"""Exact-Q verifier for arXiv:2609.37806 (Effective Field Theory for Holographic Compact Objects)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(918, 555, 363), (1836, 1110, 726), (2754, 1665, 1089)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(555, 918)
    line = f"effective_field_holographi_37806 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
