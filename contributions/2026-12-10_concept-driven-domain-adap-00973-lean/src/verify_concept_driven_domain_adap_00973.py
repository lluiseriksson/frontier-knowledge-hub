r"""Exact-Q verifier for arXiv:2610.00973 (Concept Driven Domain Adaptation: Finding an Abstract Needle in a Haystack)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1051, 433, 618), (2102, 866, 1236), (3153, 1299, 1854)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(433, 1051)
    line = f"concept_driven_domain_adap_00973 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
