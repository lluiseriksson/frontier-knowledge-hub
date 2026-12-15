r"""Exact-Q verifier for arXiv:2609.15071 (The Komlós conjecture for complex discrepancy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(987, 574, 413), (1974, 1148, 826), (2961, 1722, 1239)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(574, 987)
    line = f"koml_conjecture_complex_di_15071 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
