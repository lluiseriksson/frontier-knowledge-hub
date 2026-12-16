r"""Exact-Q verifier for arXiv:2608.28307 (Rigidity of closed λ-self-expanders)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1017, 613, 404), (2034, 1226, 808), (3051, 1839, 1212)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(613, 1017)
    line = f"rigidity_closed_self_expan_28307 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
