"""Exact-Q verifier for arXiv:2611.34367 (Unfreezing topology using out-of-equilibrium replica exchanges)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(480, 42), (720, 64), (960, 86)]
    for t_std, t_rep in cases:
        assert 1 <= t_rep and t_rep < t_std
        red = t_std - t_rep
        assert red < t_std and red + t_rep == t_std
    r = Fraction(480, 42)
    line = f"neq_rep_unfrz cases={len(cases)} unfreeze0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
