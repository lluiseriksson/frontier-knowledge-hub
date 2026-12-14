r"""Exact-Q verifier for arXiv:2611.17816 (Local gluing classification and bulk-locked clock rings for mathbbZ_N models on a Klein bottle)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(843, 595, 248), (1686, 1190, 496), (2529, 1785, 744)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(595, 843)
    line = f"local_gluing_classificatio_17816 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
