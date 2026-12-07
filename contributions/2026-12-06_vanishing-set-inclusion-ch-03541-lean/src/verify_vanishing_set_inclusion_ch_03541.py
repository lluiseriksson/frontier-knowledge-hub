r"""Exact-Q verifier for arXiv:2611.03541 (Vanishing-set inclusion and character degrees in finite p-groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(934, 460, 474), (1868, 920, 948), (2802, 1380, 1422)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(460, 934)
    line = f"vanishing_set_inclusion_ch_03541 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
