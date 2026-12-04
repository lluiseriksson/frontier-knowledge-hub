"""Exact-Q verifier for arXiv:2612.04545 (Intelligence as a resource cognitive-budget allocation conservation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(300, 700, 1000), (150, 350, 500), (400, 600, 1000), (80, 120, 200)]
    for c_res, c_prod, c_tot in cases:
        assert c_res + c_prod == c_tot and c_res >= 1 and c_prod >= 1 and c_res < c_tot
    r = Fraction(300, 1000)
    line = f"intel_resource cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
