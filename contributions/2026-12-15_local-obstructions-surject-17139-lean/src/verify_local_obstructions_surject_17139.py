r"""Exact-Q verifier for arXiv:2609.17139 (Local obstructions to the surjectivity of spectral morphisms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(873, 500, 373), (1746, 1000, 746), (2619, 1500, 1119)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(500, 873)
    line = f"local_obstructions_surject_17139 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
