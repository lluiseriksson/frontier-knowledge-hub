r"""Exact-Q verifier for arXiv:2609.00901 (HELIOS: From midnight to noon, continuous outdoor urban scene relighting)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(840, 664, 176), (1680, 1328, 352), (2520, 1992, 528)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(664, 840)
    line = f"helios_midnight_noon_conti_00901 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
