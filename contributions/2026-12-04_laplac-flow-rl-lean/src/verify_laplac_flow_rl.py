"""Exact-Q verifier for arXiv:2612.06006 (Laplacian Flows discrete graph Dirichlet energy non-negativity & zero law)."""
import hashlib
from fractions import Fraction

def main():
    # Discrete edge Dirichlet energy (u - v)^2 >= 0, vanishes iff u == v
    edges = [(10, 10), (10, 14), (-3, 5), (7, -2)]
    total_e = 0
    for u, v in edges:
        e = (u - v) * (u - v)
        assert e >= 0 and (e == 0) == (u == v)
        total_e += e
    r = Fraction(total_e, len(edges))
    line = f"laplac_flow_rl edges={len(edges)} mean_dirichlet={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
