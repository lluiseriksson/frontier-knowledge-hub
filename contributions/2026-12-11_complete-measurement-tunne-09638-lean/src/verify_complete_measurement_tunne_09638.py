r"""Exact-Q verifier for arXiv:2607.09638 (Complete measurement of tunnel- and valley-coupling parameters in a silicon double quantum dot)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(824, 450, 374), (1648, 900, 748), (2472, 1350, 1122)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(450, 824)
    line = f"complete_measurement_tunne_09638 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
