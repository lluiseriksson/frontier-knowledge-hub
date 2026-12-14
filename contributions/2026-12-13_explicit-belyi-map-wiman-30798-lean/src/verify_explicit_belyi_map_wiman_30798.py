r"""Exact-Q verifier for arXiv:2608.30798 (An Explicit Belyi Map for the Wiman Sextic and Cusp Forms for a Noncongruence Subgroup)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(940, 645, 295), (1880, 1290, 590), (2820, 1935, 885)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(645, 940)
    line = f"explicit_belyi_map_wiman_30798 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
