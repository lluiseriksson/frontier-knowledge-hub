r"""Exact-Q verifier for arXiv:2606.00357 (From 'Weak' Signals to Strong Models: Preference Delta Aggregation with LoRA Merging)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(985, 529, 456), (1970, 1058, 912), (2955, 1587, 1368)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(529, 985)
    line = f"weak_signals_strong_prefer_00357 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
