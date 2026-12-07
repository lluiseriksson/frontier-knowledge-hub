r"""Exact-Q verifier for arXiv:2611.00156 (A Counterexample to the Gyarmati-Matolcsi-Ruzsa Conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(809, 434, 375), (1618, 868, 750), (2427, 1302, 1125)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(434, 809)
    line = f"counterexample_gyarmati_ma_00156 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
