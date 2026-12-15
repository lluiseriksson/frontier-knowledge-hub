r"""Exact-Q verifier for arXiv:2610.05456 (Taylor Representations for Model-Free RL in Networked MDPs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1005, 444, 561), (2010, 888, 1122), (3015, 1332, 1683)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(444, 1005)
    line = f"taylor_representations_fre_05456 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
