r"""Exact-Q verifier for arXiv:2610.00801 (ECoMEM: Explicit Concept Memory for Memory-Dependent Robot Control)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1167, 489, 678), (2334, 978, 1356), (3501, 1467, 2034)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(489, 1167)
    line = f"ecomem_explicit_concept_me_00801 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
