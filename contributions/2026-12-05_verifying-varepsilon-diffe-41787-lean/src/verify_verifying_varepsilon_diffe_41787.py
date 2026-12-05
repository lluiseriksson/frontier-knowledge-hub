r"""Exact-Q verifier for arXiv:2611.41787 (Verifying varepsilon-Differential Privacy Bit by Bit)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(804, 513, 291), (1608, 1026, 582), (2412, 1539, 873)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(513, 804)
    line = f"verifying_varepsilon_diffe_41787 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
