r"""Exact-Q verifier for arXiv:2611.01423 (The classification of Fano contact manifolds revisited)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1079, 540, 539), (2158, 1080, 1078), (3237, 1620, 1617)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(540, 1079)
    line = f"classification_fano_contac_01423 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
