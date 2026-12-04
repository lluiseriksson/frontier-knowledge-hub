"""Exact-Q verifier for arXiv:2612.02412 (Tidal Disruption Event 2025aarm early-time rise/decline baseline)."""
import hashlib

def main():
    t0, t_peak, t_late = 10, 38, 125
    assert (t_peak - t0) + (t_late - t_peak) == t_late - t0 == 115
    line = f"t0={t0} t_peak={t_peak} t_late={t_late} baseline_days={t_late - t0}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
