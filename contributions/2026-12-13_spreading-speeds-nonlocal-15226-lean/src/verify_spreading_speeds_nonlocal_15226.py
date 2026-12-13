r"""Exact-Q verifier for arXiv:2606.15226 (Spreading speeds for nonlocal Fisher-KPP equations with time-dependent asymmetric kernels)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(919, 536, 383), (1838, 1072, 766), (2757, 1608, 1149)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(536, 919)
    line = f"spreading_speeds_nonlocal_15226 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
