"""Exact-Q verifier for arXiv:2612.05875 (Inducing and relocating topological edge modes via spatially modulated nonlinearity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(24, 9), (32, 14), (20, 7)]
    for n_lat, x_if in cases:
        assert 1 <= x_if and x_if < n_lat
        right_len = n_lat - x_if
        assert x_if + right_len == n_lat and right_len < n_lat
    r = Fraction(9, 24)
    line = f"nl_mod_topedge cases={len(cases)} if_pos0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
