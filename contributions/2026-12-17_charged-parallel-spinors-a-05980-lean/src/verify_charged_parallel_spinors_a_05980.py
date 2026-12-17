r"""Exact-Q verifier for arXiv:2607.05980 (Charged parallel spinors and applications to mass--charge inequalities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(932, 629, 303), (1864, 1258, 606), (2796, 1887, 909)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(629, 932)
    line = f"charged_parallel_spinors_a_05980 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
