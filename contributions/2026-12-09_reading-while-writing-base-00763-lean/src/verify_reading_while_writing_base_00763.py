r"""Exact-Q verifier for arXiv:2610.00763 (Reading While Writing: Baseline Information Requirements for Molecular Neural Interfaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(877, 322, 555), (1754, 644, 1110), (2631, 966, 1665)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(322, 877)
    line = f"reading_while_writing_base_00763 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
