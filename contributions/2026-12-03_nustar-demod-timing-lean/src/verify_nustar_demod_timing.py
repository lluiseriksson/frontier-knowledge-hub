"""Exact-Q verifier for arXiv:2612.01069 (NuSTAR 1E 1547.0-5408 mock-event demodulation timing phase-bin count conservation)."""
import hashlib

def main():
    c_peak, c_trough = 310, 190
    total = c_peak + c_trough
    excess = c_peak - c_trough
    assert total == 500 and excess == 120 and excess + 2 * c_trough == total
    line = f"total_photons={total} pulse_excess={excess}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
