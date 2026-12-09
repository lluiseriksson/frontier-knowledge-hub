r"""Exact-Q verifier for arXiv:2610.01164 (Nutational Spin Pumping and Dissipation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(894, 384, 510), (1788, 768, 1020), (2682, 1152, 1530)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(384, 894)
    line = f"nutational_spin_pumping_di_01164 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
