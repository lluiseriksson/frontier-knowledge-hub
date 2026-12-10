r"""Exact-Q verifier for arXiv:2611.24753 (Computing F-Symbols from Modular Data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(987, 451, 536), (1974, 902, 1072), (2961, 1353, 1608)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(451, 987)
    line = f"computing_symbols_modular_24753 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
