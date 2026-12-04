"""Exact-Q verifier for arXiv:2612.01703 (LLM vs human colour-naming perceptual-cube L1 distance symmetry)."""
import hashlib

def main():
    c1, c2 = (120, 40, 200), (85, 95, 160)
    d12 = sum(abs(a - b) for a, b in zip(c1, c2))
    d21 = sum(abs(b - a) for a, b in zip(c1, c2))
    assert d12 == d21 == 130
    line = f"d12={d12} d21={d21}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
