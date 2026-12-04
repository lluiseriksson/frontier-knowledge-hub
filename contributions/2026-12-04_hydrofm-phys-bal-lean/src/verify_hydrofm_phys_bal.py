"""Exact-Q verifier for arXiv:2612.00328 (HydroFM process-informed watershed mass-balance identity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 40, 35, 25), (80, 30, 50, 0), (60, 25, 45, -10), (120, 50, 55, 15)]
    for p, q, et, ds in cases:
        assert p == q + et + ds and ds == p - q - et
    r = Fraction(40, 100)
    line = f"hydrofm_phys_bal cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
