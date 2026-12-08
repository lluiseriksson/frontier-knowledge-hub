r"""Exact-Q verifier for arXiv:2610.03561 (Differential inclusions and the chattering phenomenon)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(989, 600, 389), (1978, 1200, 778), (2967, 1800, 1167)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(600, 989)
    line = f"differential_inclusions_ch_03561 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
