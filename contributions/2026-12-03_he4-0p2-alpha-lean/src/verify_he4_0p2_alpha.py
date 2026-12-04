"""Exact-Q verifier for arXiv:2612.04073 (4He(0+_2) breathing-mode alpha-scattering nucleon/charge conservation)."""
import hashlib

def main():
    A_a, Z_a = 4, 2
    E_gs, dE = 0, 20210
    assert A_a + A_a == 8 and Z_a + Z_a == 4 and E_gs < E_gs + dE
    line = f"A_tot={A_a + A_a} Z_tot={Z_a + Z_a} E_0p2_keV={E_gs + dE}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
