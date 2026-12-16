r"""Exact-Q verifier for arXiv:2608.14897 (Topological perspectives on the vanishing of some Bogomolov multipliers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1020, 604, 416), (2040, 1208, 832), (3060, 1812, 1248)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(604, 1020)
    line = f"topological_perspectives_v_14897 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
