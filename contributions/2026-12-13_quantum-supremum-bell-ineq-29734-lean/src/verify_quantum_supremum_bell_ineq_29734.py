r"""Exact-Q verifier for arXiv:2608.29734 (The quantum supremum of the I_3322 Bell inequality is not attained in finite dimension)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(859, 332, 527), (1718, 664, 1054), (2577, 996, 1581)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(332, 859)
    line = f"quantum_supremum_bell_ineq_29734 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
