"""Exact-Q verifier for arXiv:2612.01412 (FinchGE grammatical evolution modular codon-to-production mapping)."""
import hashlib

def main():
    codon, n_prods = 137, 6
    choice = codon % n_prods
    assert choice == 5 and 0 <= choice < n_prods
    line = f"codon={codon} productions={n_prods} selected_rule={choice}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
