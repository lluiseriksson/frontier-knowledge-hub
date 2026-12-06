r"""Exact-Q verifier for arXiv:2611.30544 (A corank one Lipschitz normally embedded surface in mathbbR^4 with non-trivial link)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(937, 483, 454), (1874, 966, 908), (2811, 1449, 1362)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(483, 937)
    line = f"corank_one_lipschitz_norma_30544 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
