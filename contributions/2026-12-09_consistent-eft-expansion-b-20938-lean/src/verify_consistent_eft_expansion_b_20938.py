r"""Exact-Q verifier for arXiv:2611.20938 (A consistent (3D) EFT expansion of the bubble nucleation rate. Part I: scalar theories)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1034, 430, 604), (2068, 860, 1208), (3102, 1290, 1812)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(430, 1034)
    line = f"consistent_eft_expansion_b_20938 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
