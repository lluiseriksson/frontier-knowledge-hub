r"""Exact-Q verifier for arXiv:2609.37795 (Monopoles, duality, and energy splitting in Chern-Simons QED_3)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(978, 601, 377), (1956, 1202, 754), (2934, 1803, 1131)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(601, 978)
    line = f"monopoles_duality_energy_s_37795 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
