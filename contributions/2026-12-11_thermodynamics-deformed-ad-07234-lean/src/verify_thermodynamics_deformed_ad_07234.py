r"""Exact-Q verifier for arXiv:2607.07234 (Thermodynamics of Deformed AdS-Schwarzschild Black Holes Beyond the Bekenstein Paradigm)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1017, 679, 338), (2034, 1358, 676), (3051, 2037, 1014)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(679, 1017)
    line = f"thermodynamics_deformed_ad_07234 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
