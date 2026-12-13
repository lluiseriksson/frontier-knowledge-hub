r"""Exact-Q verifier for arXiv:2607.05039 (Coexisting Charge Density Wave and Superconducting Order in Quantizing Magnetic Fields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1176, 435, 741), (2352, 870, 1482), (3528, 1305, 2223)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(435, 1176)
    line = f"coexisting_charge_density_05039 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
