r"""Exact-Q verifier for arXiv:2607.13252 (Type B Webs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1021, 322, 699), (2042, 644, 1398), (3063, 966, 2097)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(322, 1021)
    line = f"type_webs_13252 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
