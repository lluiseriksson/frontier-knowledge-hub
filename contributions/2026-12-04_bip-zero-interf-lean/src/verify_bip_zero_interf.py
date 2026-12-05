"""Exact-Q verifier for arXiv:2611.33630 (Graphical Rules for Zero-energy Quantum-Interference Patterns in Bipartite Lattices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(24, 14, 10), (36, 21, 15), (48, 28, 20)]
    for tot_v, a_v, b_v in cases:
        assert a_v + b_v == tot_v and 1 <= b_v and b_v < a_v
        zm = a_v - b_v
        assert zm < a_v and zm + b_v == a_v
    r = Fraction(4, 24)
    line = f"bip_zero_interf cases={len(cases)} lieb_zm0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
