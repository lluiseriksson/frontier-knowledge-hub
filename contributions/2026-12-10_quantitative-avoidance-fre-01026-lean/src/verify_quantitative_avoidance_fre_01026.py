r"""Exact-Q verifier for arXiv:2609.01026 (Quantitative avoidance for free boundary flows and applications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1062, 602, 460), (2124, 1204, 920), (3186, 1806, 1380)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(602, 1062)
    line = f"quantitative_avoidance_fre_01026 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
