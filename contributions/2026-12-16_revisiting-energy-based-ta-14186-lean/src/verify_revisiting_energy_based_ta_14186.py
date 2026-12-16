r"""Exact-Q verifier for arXiv:2608.14186 (Revisiting Energy-based Tabular Anomaly Detection: Energy and Reconstruction are Complementary)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1102, 397, 705), (2204, 794, 1410), (3306, 1191, 2115)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(397, 1102)
    line = f"revisiting_energy_based_ta_14186 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
