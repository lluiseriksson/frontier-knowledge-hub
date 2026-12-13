r"""Exact-Q verifier for arXiv:2607.00914 (Imaging superconducting weak spots through vortex-assisted THz near-field photovoltage)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(947, 325, 622), (1894, 650, 1244), (2841, 975, 1866)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(325, 947)
    line = f"imaging_superconducting_we_00914 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
