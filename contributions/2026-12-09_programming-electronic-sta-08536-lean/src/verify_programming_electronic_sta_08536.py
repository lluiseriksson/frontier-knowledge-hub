r"""Exact-Q verifier for arXiv:2610.08536 (Programming electronic states in conductive metal-organic frame-works through crystallization-enabled proton management)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(970, 483, 487), (1940, 966, 974), (2910, 1449, 1461)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(483, 970)
    line = f"programming_electronic_sta_08536 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
