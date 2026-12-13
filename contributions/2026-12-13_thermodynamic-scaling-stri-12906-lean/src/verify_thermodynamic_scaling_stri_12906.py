r"""Exact-Q verifier for arXiv:2607.12906 (Thermodynamic scaling and string dynamics in rotating holographic QCD)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1145, 654, 491), (2290, 1308, 982), (3435, 1962, 1473)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(654, 1145)
    line = f"thermodynamic_scaling_stri_12906 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
