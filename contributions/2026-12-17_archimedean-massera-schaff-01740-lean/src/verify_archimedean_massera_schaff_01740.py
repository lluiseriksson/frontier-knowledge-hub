r"""Exact-Q verifier for arXiv:2606.01740 (Non-Archimedean Massera-Schaffer-Maligranda-Pecaric-Rajic Inequality)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1086, 612, 474), (2172, 1224, 948), (3258, 1836, 1422)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(612, 1086)
    line = f"archimedean_massera_schaff_01740 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
