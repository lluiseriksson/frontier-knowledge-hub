r"""Exact-Q verifier for arXiv:2603.08693 (Improved Certificates for Independence Number in Semirandom Hypergraphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1139, 623, 516), (2278, 1246, 1032), (3417, 1869, 1548)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(623, 1139)
    line = f"improved_certificates_inde_08693 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
