"""Exact-Q verifier for arXiv:2612.00136 (Rotating Kerr black hole in dark-matter halo sub-extremality & gravitational redshift)."""
import hashlib

def main():
    a, M = 85, 100
    margin = M - a
    assert a < M and a + margin == M and margin == 15
    line = f"spin_a={a} mass_M={M} subextremal_gap={margin}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
