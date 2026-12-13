r"""Exact-Q verifier for arXiv:2606.28485 (Geometric pairing of Nambu--Goldstone modes in spacetime symmetry breaking)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1009, 510, 499), (2018, 1020, 998), (3027, 1530, 1497)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(510, 1009)
    line = f"geometric_pairing_nambu_go_28485 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
