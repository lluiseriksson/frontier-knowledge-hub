"""Exact-Q verifier for arXiv:2612.03490 (Profit-Sharing rationality geometric credit decay positivity)."""
import hashlib
from fractions import Fraction

def main():
    r_rew, gamma = Fraction(100, 1), Fraction(1, 2)
    c0, c1, c2 = r_rew, r_rew * gamma, r_rew * gamma * gamma
    assert c0 > c1 > c2 > 0
    line = f"c0={c0} c1={c1} c2={c2} monotone_decay=True"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
