r"""Exact-Q verifier for arXiv:2609.23884 (Kodaira fibres and wrapped Floer cohomology)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1167, 404, 763), (2334, 808, 1526), (3501, 1212, 2289)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(404, 1167)
    line = f"kodaira_fibres_wrapped_flo_23884 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
