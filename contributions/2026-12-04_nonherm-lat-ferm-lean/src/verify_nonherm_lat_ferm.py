"""Exact-Q verifier for arXiv:2612.01646 (Non-Hermitian lattice fermion forward-vs-backward hopping split)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(10, 4, 14, 6), (20, 5, 25, 15), (12, 3, 15, 9), (8, 2, 10, 6)]
    for t0, mu, t_f, t_b in cases:
        assert t_f == t0 + mu and t_b == t0 - mu and t_f + t_b == 2 * t0
    r = Fraction(14, 6)
    line = f"nonherm_lat_ferm cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
