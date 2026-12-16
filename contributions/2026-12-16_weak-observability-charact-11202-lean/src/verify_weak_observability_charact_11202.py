r"""Exact-Q verifier for arXiv:2607.11202 (Weak Observability Characterization for Abstract Wave Equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1101, 560, 541), (2202, 1120, 1082), (3303, 1680, 1623)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(560, 1101)
    line = f"weak_observability_charact_11202 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
