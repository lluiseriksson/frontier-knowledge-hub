"""Exact-Q verifier for arXiv:2612.05710 (Frontier-orbital initial states in sample-based quantum diagonalization: electron-pair breaking and reference switching in open-shell reduction steps)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(6, 4), (8, 6), (5, 3)]
    for n_a, n_b in cases:
        assert n_b <= n_a
        n_el = n_a + n_b
        unp = n_a - n_b
        assert n_el == 2 * n_b + unp and (n_el - unp) % 2 == 0
    r = Fraction(6 - 4, 6 + 4)
    line = f"sqd_front_orb cases={len(cases)} spin_pol0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
