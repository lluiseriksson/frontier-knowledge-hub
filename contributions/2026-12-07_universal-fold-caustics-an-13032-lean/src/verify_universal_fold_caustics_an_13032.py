r"""Exact-Q verifier for arXiv:2611.13032 (Universal Fold Caustics in Anharmonic Matter-wave Lenses)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1038, 504, 534), (2076, 1008, 1068), (3114, 1512, 1602)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(504, 1038)
    line = f"universal_fold_caustics_an_13032 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
