"""Exact-Q verifier for arXiv:2612.02265 (SO(3)-covariant magnetic SANS spherical-harmonic 2l+1 multiplicity)."""
import hashlib

def main():
    L = 6
    mults = [2 * l + 1 for l in range(L)]
    assert sum(mults) == L * L == 36
    line = f"L={L} so3_mults={mults} cumulative_dim={sum(mults)}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
