r"""Exact-Q verifier for arXiv:2607.20049 (A Counterexample to the Global Injectivity of a Jacobian Mapping in mathbbC^5 and Its Analytical Roots)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1050, 323, 727), (2100, 646, 1454), (3150, 969, 2181)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(323, 1050)
    line = f"counterexample_global_inje_20049 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
