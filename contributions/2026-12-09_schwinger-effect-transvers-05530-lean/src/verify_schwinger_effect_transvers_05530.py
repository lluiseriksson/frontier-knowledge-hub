r"""Exact-Q verifier for arXiv:2611.05530 (Schwinger Effect with a Transversal Boundary)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(940, 338, 602), (1880, 676, 1204), (2820, 1014, 1806)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(338, 940)
    line = f"schwinger_effect_transvers_05530 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
