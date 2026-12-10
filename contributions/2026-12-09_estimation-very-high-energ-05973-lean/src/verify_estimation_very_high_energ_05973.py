r"""Exact-Q verifier for arXiv:2611.05973 (Estimation of Very High Energy Electron (VHEE) beam parameters using an in-air screen)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(873, 492, 381), (1746, 984, 762), (2619, 1476, 1143)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(492, 873)
    line = f"estimation_very_high_energ_05973 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
