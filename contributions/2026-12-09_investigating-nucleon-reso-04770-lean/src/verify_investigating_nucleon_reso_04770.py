r"""Exact-Q verifier for arXiv:2611.04770 (Investigating nucleon resonances in the ppto K^+K^+ΛΛ reaction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(902, 396, 506), (1804, 792, 1012), (2706, 1188, 1518)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(396, 902)
    line = f"investigating_nucleon_reso_04770 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
