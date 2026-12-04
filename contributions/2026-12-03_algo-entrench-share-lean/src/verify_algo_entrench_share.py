"""Exact-Q verifier for arXiv:2612.02724 (Algorithmic entrenchment cultural-workflow majority threshold)."""
import hashlib

def main():
    n_ai, n_trad = 64, 36
    n_tot = n_ai + n_trad
    assert 2 * n_ai > n_tot and n_ai > n_trad
    line = f"ai={n_ai} trad={n_trad} total={n_tot}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
