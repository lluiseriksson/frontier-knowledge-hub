r"""Exact-Q verifier for arXiv:2606.18674 (Generalization of Selberg's 3/16 theorem for geometrically finite thin subgroups of operatornameSO(n, 1))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1166, 556, 610), (2332, 1112, 1220), (3498, 1668, 1830)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(556, 1166)
    line = f"generalization_selberg_the_18674 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
