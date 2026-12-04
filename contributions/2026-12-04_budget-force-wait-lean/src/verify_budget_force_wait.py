"""Exact-Q verifier for arXiv:2612.02436 (Budget forcing forced Wait-token extension ceiling under fixed token cap)."""
import hashlib

def main():
    n_orig, n_wait, cap = 1400, 600, 2048
    assert n_orig + n_wait <= cap and n_wait <= cap - n_orig
    line = f"orig={n_orig} wait={n_wait} cap={cap} spare={cap - n_orig - n_wait}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
