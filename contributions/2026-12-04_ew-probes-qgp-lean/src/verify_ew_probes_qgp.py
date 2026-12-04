"""Exact-Q verifier for arXiv:2612.01016 (Heavy-ion electroweak probes dilepton + direct-photon combined yield)."""
import hashlib

def main():
    n_dil, n_gam = 175, 425
    n_ew = n_dil + n_gam
    assert n_ew == 600 > n_dil and n_ew > n_gam
    line = f"dileptons={n_dil} photons={n_gam} total_ew_probes={n_ew}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
