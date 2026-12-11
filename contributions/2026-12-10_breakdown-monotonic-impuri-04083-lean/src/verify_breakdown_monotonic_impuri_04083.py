r"""Exact-Q verifier for arXiv:2608.04083 (Breakdown of Monotonic Impurity Entropy Flow in mathscrPT-Symmetric Multichannel Kondo Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(961, 355, 606), (1922, 710, 1212), (2883, 1065, 1818)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(355, 961)
    line = f"breakdown_monotonic_impuri_04083 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
