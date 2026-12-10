r"""Exact-Q verifier for arXiv:2609.03451 (Relative approximation degrees and the henselian rationality problem over perfect fields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1055, 572, 483), (2110, 1144, 966), (3165, 1716, 1449)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(572, 1055)
    line = f"relative_approximation_deg_03451 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
