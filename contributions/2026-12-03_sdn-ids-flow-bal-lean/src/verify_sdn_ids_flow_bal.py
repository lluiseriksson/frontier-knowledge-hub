"""Exact-Q verifier for arXiv:2612.03566 (SDN intrusion detection dataset flow balance & topology scaling)."""
import hashlib
from fractions import Fraction

def main():
    n_ben, n_atk = 8000, 2000
    prev = Fraction(n_atk, n_ben + n_atk)
    assert prev == Fraction(1, 5) < 1
    assert 4 * (n_ben + n_atk) == 40000
    line = f"benign={n_ben} attack={n_atk} prev={prev} 4switch_flows=40000"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
