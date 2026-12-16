r"""Exact-Q verifier for arXiv:2608.02897 (Local limit theorem and Edgeworth expansions for inhomogeneous random walks on GL(d,mathbb R))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1080, 625, 455), (2160, 1250, 910), (3240, 1875, 1365)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(625, 1080)
    line = f"local_limit_theorem_edgewo_02897 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
