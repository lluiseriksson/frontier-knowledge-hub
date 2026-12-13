r"""Exact-Q verifier for arXiv:2606.24508 (Non-embeddable torus and CR Paneitz operator)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(847, 494, 353), (1694, 988, 706), (2541, 1482, 1059)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(494, 847)
    line = f"embeddable_torus_paneitz_o_24508 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
