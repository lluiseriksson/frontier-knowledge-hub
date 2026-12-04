"""Exact-Q verifier for arXiv:2612.01493 (Prompt-induced residual trajectory telescoping sum across layers)."""
import hashlib

def main():
    h0, d1, d2, d3 = 10, 4, -2, 7
    h1 = h0 + d1
    h2 = h1 + d2
    h3 = h2 + d3
    assert h3 - h0 == d1 + d2 + d3 == 9
    line = f"h0={h0} h3={h3} total_residual={h3 - h0}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
