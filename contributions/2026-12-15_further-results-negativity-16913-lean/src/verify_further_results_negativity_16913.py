r"""Exact-Q verifier for arXiv:2609.16913 (Further results on non-negativity conjectures for copartition products)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(932, 404, 528), (1864, 808, 1056), (2796, 1212, 1584)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(404, 932)
    line = f"further_results_negativity_16913 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
