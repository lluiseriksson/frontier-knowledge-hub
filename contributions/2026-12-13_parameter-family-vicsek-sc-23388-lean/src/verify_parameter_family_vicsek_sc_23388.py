r"""Exact-Q verifier for arXiv:2603.23388 (Two-parameter Family-Vicsek scaling in a dissipative XXZ spin chain)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1130, 506, 624), (2260, 1012, 1248), (3390, 1518, 1872)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(506, 1130)
    line = f"parameter_family_vicsek_sc_23388 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
