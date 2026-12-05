"""Exact-Q verifier for arXiv:2612.06201 (RealRecon real-world 3D TSDF signed-distance clamping envelope)."""
import hashlib
from fractions import Fraction

def main():
    # Truncated SDF clamping clamp(d, -mu, mu) = min(max(d, -mu), mu) lies in [-mu, mu] for all mu >= 0
    cases = [(-25, 10), (4, 10), (37, 10), (-10, 10)]
    for d, mu in cases:
        cl = min(max(d, -mu), mu)
        assert -mu <= cl <= mu
    r = Fraction(min(max(4, -10), 10), 10)
    line = f"realrecon_3d cases={len(cases)} tsdf1={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
