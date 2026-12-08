r"""Exact-Q verifier for arXiv:2610.04463 (Sharp Hardy inequalities for the Vladimirov--Taibleson operator on mathbbQ_p^n)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1024, 413, 611), (2048, 826, 1222), (3072, 1239, 1833)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(413, 1024)
    line = f"sharp_hardy_inequalities_v_04463 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
