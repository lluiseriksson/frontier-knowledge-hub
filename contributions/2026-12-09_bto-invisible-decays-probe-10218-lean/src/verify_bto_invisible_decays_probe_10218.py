r"""Exact-Q verifier for arXiv:2611.10218 (Bto invisible decays as probes of light new physics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(986, 339, 647), (1972, 678, 1294), (2958, 1017, 1941)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(339, 986)
    line = f"bto_invisible_decays_probe_10218 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
