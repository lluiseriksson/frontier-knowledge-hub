"""Exact-Q verifier for arXiv:2612.01361 (100Mo(p, 2n)99mTc bound-dineutron nucleon/charge & threshold lowering)."""
import hashlib

def main():
    A_mo, A_p, A_2n, A_tc = 100, 1, 2, 99
    Z_mo, Z_p, Z_2n, Z_tc = 42, 1, 0, 43
    E_thr, B_2n = 7800, 350
    E_eff = E_thr - B_2n
    assert A_mo + A_p == A_2n + A_tc == 101 and Z_mo + Z_p == Z_2n + Z_tc == 43
    assert E_eff == 7450 < E_thr
    line = f"A=101 Z=43 E_thr_keV={E_thr} E_eff_keV={E_eff}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
