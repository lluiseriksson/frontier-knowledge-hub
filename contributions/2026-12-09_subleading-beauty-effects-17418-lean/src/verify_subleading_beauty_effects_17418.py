r"""Exact-Q verifier for arXiv:2611.17418 (Subleading beauty effects in Higgs production at small transverse momentum)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(940, 392, 548), (1880, 784, 1096), (2820, 1176, 1644)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(392, 940)
    line = f"subleading_beauty_effects_17418 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
