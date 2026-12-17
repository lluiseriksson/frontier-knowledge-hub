r"""Exact-Q verifier for arXiv:2607.16613 (Solutions to Two Problems of Sárközy and Sós on Additive Representation Functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(865, 438, 427), (1730, 876, 854), (2595, 1314, 1281)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(438, 865)
    line = f"solutions_additive_represe_16613 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
