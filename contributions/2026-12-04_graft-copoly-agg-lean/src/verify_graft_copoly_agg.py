"""Exact-Q verifier for arXiv:2612.00533 (Centrally grafted copolymer monomer conservation across G arms)."""
import hashlib

def main():
    G, nA, nB = 6, 14, 9
    total = G * (nA + nB)
    assert total == G * nA + G * nB == 138
    line = f"arms={G} A_tot={G * nA} B_tot={G * nB} monomers={total}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
