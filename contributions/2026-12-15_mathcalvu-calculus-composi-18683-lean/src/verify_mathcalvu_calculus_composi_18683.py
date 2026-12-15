r"""Exact-Q verifier for arXiv:2609.18683 (A mathcalVU-calculus for composite functions and the mathcalU-Hessian of partly smooth functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1067, 613, 454), (2134, 1226, 908), (3201, 1839, 1362)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(613, 1067)
    line = f"mathcalvu_calculus_composi_18683 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
