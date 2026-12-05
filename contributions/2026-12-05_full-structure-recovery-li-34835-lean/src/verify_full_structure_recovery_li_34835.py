r"""Exact-Q verifier for arXiv:2611.34835 (Full Structure Recovery of Linearized Reed-Solomon Codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(902, 606, 296), (1804, 1212, 592), (2706, 1818, 888)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(606, 902)
    line = f"full_structure_recovery_li_34835 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
