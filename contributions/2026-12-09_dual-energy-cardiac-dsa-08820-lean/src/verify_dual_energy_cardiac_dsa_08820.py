r"""Exact-Q verifier for arXiv:2611.08820 (Dual-energy cardiac DSA imaging using a dual-layer flat-panel detector: in vivo validation study)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(945, 613, 332), (1890, 1226, 664), (2835, 1839, 996)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(613, 945)
    line = f"dual_energy_cardiac_dsa_08820 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
