"""Exact-Q verifier for arXiv:2612.02733 (Odd [n]cumulene sp-carbon count parity 2k + 2)."""
import hashlib

def main():
    for k in range(1, 6):
        n_bonds = 2 * k + 1
        n_carbons = n_bonds + 1
        assert n_carbons == 2 * (k + 1) and n_carbons % 2 == 0
    line = "odd_cumulenes_1_to_5_even_carbon_parity=True"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
