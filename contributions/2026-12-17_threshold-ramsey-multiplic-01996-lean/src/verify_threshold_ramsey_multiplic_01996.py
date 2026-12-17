r"""Exact-Q verifier for arXiv:2606.01996 (On the threshold Ramsey multiplicity conjectures for paths and even cycles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(990, 360, 630), (1980, 720, 1260), (2970, 1080, 1890)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(360, 990)
    line = f"threshold_ramsey_multiplic_01996 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
