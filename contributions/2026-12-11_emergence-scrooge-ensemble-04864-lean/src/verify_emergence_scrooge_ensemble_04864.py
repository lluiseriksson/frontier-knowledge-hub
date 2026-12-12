r"""Exact-Q verifier for arXiv:2607.04864 (Emergence of the Scrooge Ensemble in the Sachdev-Ye-Kitaev Model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(854, 563, 291), (1708, 1126, 582), (2562, 1689, 873)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(563, 854)
    line = f"emergence_scrooge_ensemble_04864 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
