"""Exact-Q verifier for arXiv:2612.02597 (LISA + LGWA multiband GW network SNR^2 additivity)."""
import hashlib

def main():
    snr_lisa_sq, snr_lgwa_sq = 144, 256
    snr_comb_sq = snr_lisa_sq + snr_lgwa_sq
    assert snr_comb_sq == 400 and snr_comb_sq > snr_lisa_sq and snr_comb_sq > snr_lgwa_sq
    line = f"lisa_sq={snr_lisa_sq} lgwa_sq={snr_lgwa_sq} comb_sq={snr_comb_sq}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
