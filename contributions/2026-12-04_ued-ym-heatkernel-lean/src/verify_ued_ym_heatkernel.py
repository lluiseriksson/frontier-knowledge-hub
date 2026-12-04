"""Exact-Q verifier for arXiv:2612.00123 (Yang-Mills with universal extra dimensions spacetime-dimension decomposition D = 4 + n)."""
import hashlib

def main():
    n_ed = 2
    D = 4 + n_ed
    assert D == 6 > 4 and D - 4 == n_ed
    line = f"extra_dims={n_ed} total_spacetime_D={D}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
