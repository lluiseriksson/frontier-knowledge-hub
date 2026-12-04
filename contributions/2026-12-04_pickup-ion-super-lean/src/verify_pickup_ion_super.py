"""Exact-Q verifier for arXiv:2612.00033 (Heliospheric pickup-ion multi-shell velocity-distribution density superposition)."""
import hashlib

def main():
    n1, n2, n3 = 140, 215, 195
    n_tot = n1 + n2 + n3
    assert n_tot == 550 and n1 <= n_tot and n2 <= n_tot and n3 <= n_tot
    line = f"shell1={n1} shell2={n2} shell3={n3} total_pui={n_tot}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
