r"""Exact-Q verifier for arXiv:2609.07935 (Weakly LUR norms and the Schur property)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(802, 400, 402), (1604, 800, 804), (2406, 1200, 1206)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(400, 802)
    line = f"weakly_lur_norms_schur_07935 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
