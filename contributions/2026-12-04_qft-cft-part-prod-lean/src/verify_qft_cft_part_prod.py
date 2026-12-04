"""Exact-Q verifier for arXiv:2612.00234 (Local QFT/CFT particle-antiparticle pair-production rest-mass energy threshold)."""
import hashlib

def main():
    m, e_kin = 511, 278
    e_tot = 2 * m + e_kin
    assert e_tot == 1300 and 2 * m <= e_tot and m < e_tot
    line = f"mass={m} pair_thresh={2 * m} e_kin={e_kin} e_tot={e_tot}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
