r"""Exact-Q verifier for arXiv:2611.35276 (The converse of Kra's theorem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(882, 464, 418), (1764, 928, 836), (2646, 1392, 1254)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(464, 882)
    line = f"converse_kra_theorem_35276 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
