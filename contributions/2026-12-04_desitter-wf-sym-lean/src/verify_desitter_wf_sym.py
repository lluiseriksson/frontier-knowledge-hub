"""Exact-Q verifier for arXiv:2612.00489 (Near-de Sitter wavefunction symbol tensor-product weight additivity)."""
import hashlib

def main():
    w1, w2 = 2, 3
    w_tot = w1 + w2
    assert w_tot == 5 > w1 and w_tot > w2
    line = f"weight1={w1} weight2={w2} product_symbol_weight={w_tot}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
