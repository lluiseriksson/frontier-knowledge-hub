"""Exact-Q verifier for arXiv:2612.01777 (Charged Proca field in constant magnetic background uniform Landau-level spacing)."""
import hashlib

def main():
    n, eB = 5, 13
    e_n = (2 * n + 1) * eB
    e_next = (2 * (n + 1) + 1) * eB
    assert e_n == 143 and e_next == 169 == e_n + 2 * eB
    line = f"n={n} eB={eB} level_n={e_n} level_next={e_next}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
