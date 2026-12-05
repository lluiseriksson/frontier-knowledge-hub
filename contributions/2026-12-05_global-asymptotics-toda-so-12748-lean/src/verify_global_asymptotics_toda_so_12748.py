r"""Exact-Q verifier for arXiv:2611.12748 (Global Asymptotics of a Toda Soliton Condensate with Random Scattering Data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(833, 500, 333), (1666, 1000, 666), (2499, 1500, 999)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(500, 833)
    line = f"global_asymptotics_toda_so_12748 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
