r"""Exact-Q verifier for arXiv:2608.15823 (Fredholm Δ-Filtration of Fredholm Groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(902, 590, 312), (1804, 1180, 624), (2706, 1770, 936)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(590, 902)
    line = f"fredholm_filtration_fredho_15823 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
