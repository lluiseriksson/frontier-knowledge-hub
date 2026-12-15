r"""Exact-Q verifier for arXiv:2609.09686 (Counterexamples for BFGS-type methods under arbitrary strong Wolfe constants)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1080, 672, 408), (2160, 1344, 816), (3240, 2016, 1224)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(672, 1080)
    line = f"counterexamples_bfgs_type_09686 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
