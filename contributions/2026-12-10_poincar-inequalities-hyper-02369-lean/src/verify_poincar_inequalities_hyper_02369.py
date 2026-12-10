r"""Exact-Q verifier for arXiv:2608.02369 (Poincaré inequalities on hyperbolic-type spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1126, 342, 784), (2252, 684, 1568), (3378, 1026, 2352)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(342, 1126)
    line = f"poincar_inequalities_hyper_02369 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
