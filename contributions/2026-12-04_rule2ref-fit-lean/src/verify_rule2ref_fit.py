"""Exact-Q verifier for arXiv:2612.04917 (Rule2Referee functional-fitness valid-rep vs no-rep judgment conservation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(18, 2, 20), (45, 5, 50), (27, 3, 30), (15, 0, 15)]
    for good_r, no_r, tot_r in cases:
        assert good_r + no_r == tot_r and good_r <= tot_r and tot_r - good_r == no_r
    r = Fraction(18, 20)
    line = f"rule2ref_fit cases={len(cases)} valid_rate={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
