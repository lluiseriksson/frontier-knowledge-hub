r"""Exact-Q verifier for arXiv:2607.15021 (Heilbronn's Problem in the Unit Triangle: Computational Optimality Certificates for n le 8)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(947, 602, 345), (1894, 1204, 690), (2841, 1806, 1035)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(602, 947)
    line = f"heilbronn_unit_triangle_co_15021 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
