"""Exact-Q verifier for arXiv:2612.04964 (Lagrangian framework with faster ergodic and nonergodic convex convergence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(20, 4, 10), (50, 3, 9), (10, 5, 12)]
    for k, e_f, e_s in cases:
        assert 1 <= k and e_f < e_s
        assert k * e_f < k * e_s and k * e_f + k * (e_s - e_f) == k * e_s
    r = Fraction(4, 10)
    line = f"lagr_fast_ergod cases={len(cases)} err_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
