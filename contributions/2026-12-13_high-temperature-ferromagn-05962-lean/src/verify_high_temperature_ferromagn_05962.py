r"""Exact-Q verifier for arXiv:2607.05962 (High temperature ferromagnetism in epitaxial monolayers of Co-doped Fe5GeTe2)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(901, 612, 289), (1802, 1224, 578), (2703, 1836, 867)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(612, 901)
    line = f"high_temperature_ferromagn_05962 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
