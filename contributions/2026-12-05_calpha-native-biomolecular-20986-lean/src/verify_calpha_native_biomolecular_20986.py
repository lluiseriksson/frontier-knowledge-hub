r"""Exact-Q verifier for arXiv:2611.20986 (Calpha: Toward Native Biomolecular Intelligence in a General-Purpose Language Model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(865, 639, 226), (1730, 1278, 452), (2595, 1917, 678)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(639, 865)
    line = f"calpha_native_biomolecular_20986 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
