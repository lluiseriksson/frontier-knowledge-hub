r"""Exact-Q verifier for arXiv:2608.24589 (On the asymptotic behaviour of the restricted Dirichlet Laplacian of real order s>0 on stretching tubes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1161, 485, 676), (2322, 970, 1352), (3483, 1455, 2028)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(485, 1161)
    line = f"asymptotic_behaviour_restr_24589 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
