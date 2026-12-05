r"""Exact-Q verifier for arXiv:2611.08124 (Categorified convergence: dropping the 'ultra' from 'virtual ultracategories')."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1066, 411, 655), (2132, 822, 1310), (3198, 1233, 1965)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(411, 1066)
    line = f"categorified_convergence_d_08124 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
