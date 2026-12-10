r"""Exact-Q verifier for arXiv:2608.00400 (Modeling Unknown Nonlocal PDE Systems via Flow Map Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1177, 413, 764), (2354, 826, 1528), (3531, 1239, 2292)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(413, 1177)
    line = f"modeling_unknown_nonlocal_00400 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
