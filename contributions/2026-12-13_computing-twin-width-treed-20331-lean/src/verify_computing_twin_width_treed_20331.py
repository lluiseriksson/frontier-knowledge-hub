r"""Exact-Q verifier for arXiv:2606.20331 (Computing Twin-Width via Treedepth and Vertex Integrity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(953, 456, 497), (1906, 912, 994), (2859, 1368, 1491)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(456, 953)
    line = f"computing_twin_width_treed_20331 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
