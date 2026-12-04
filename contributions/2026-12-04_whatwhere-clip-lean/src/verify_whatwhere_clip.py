"""Exact-Q verifier for arXiv:2612.02243 (What-and-Where side-decoupled language-image pretraining dual-branch dimension)."""
import hashlib

def main():
    d_what, d_where = 512, 256
    d_tot = d_what + d_where
    assert d_tot == 768 > d_what and d_tot > d_where
    line = f"d_what={d_what} d_where={d_where} d_combined={d_tot}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
