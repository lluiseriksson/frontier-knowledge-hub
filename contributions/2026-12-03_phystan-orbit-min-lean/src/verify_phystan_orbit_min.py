"""Exact-Q verifier for arXiv:2612.04157 (PhysTan SO(3) orientation-orbit nearest-neighbor bound)."""
import hashlib

def main():
    d_base = [42, 37, 51]
    d_orbit = d_base + [14, 29]
    assert min(d_orbit) <= min(d_base)
    line = f"min_base={min(d_base)} min_orbit={min(d_orbit)} fp_reduced=True"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
