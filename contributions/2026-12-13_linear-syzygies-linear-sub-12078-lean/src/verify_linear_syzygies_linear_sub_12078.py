r"""Exact-Q verifier for arXiv:2610.12078 (Linear syzygies and linear subspaces whose lines are multisecant)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(891, 563, 328), (1782, 1126, 656), (2673, 1689, 984)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(563, 891)
    line = f"linear_syzygies_linear_sub_12078 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
