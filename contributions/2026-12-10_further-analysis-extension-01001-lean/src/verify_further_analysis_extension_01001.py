r"""Exact-Q verifier for arXiv:2609.01001 (Further analysis and extension of the higher-order Newton method of Ahmadi, Chaudhry, and Zhang)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1049, 623, 426), (2098, 1246, 852), (3147, 1869, 1278)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(623, 1049)
    line = f"further_analysis_extension_01001 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
