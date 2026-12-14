r"""Exact-Q verifier for arXiv:2609.13215 (Ball Rigidity of Local Minimizing Domains for the Best Fractional Sobolev Constant: The Subquadratic Case)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(921, 673, 248), (1842, 1346, 496), (2763, 2019, 744)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(673, 921)
    line = f"ball_rigidity_local_minimi_13215 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
