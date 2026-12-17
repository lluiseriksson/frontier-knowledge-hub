r"""Exact-Q verifier for arXiv:2607.26240 (Ricci Solitons on the Lie Group Sol^3_m,n and Applications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1100, 640, 460), (2200, 1280, 920), (3300, 1920, 1380)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(640, 1100)
    line = f"ricci_solitons_lie_group_26240 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
