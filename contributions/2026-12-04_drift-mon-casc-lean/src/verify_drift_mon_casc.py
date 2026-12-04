"""Exact-Q verifier for arXiv:2612.06122 (Drift Monitor selective smart-model escalation cost savings)."""
import hashlib
from fractions import Fraction

def main():
    # Calling expensive model c_big only on k_drift < N drifted queries and cheap model c_small < c_big on (N - k_drift)
    # strictly beats always calling c_big: k_drift * c_big + (N - k_drift) * c_small < N * c_big!
    cases = [(100, 15, 2, 20), (500, 40, 1, 15), (200, 25, 3, 30)]
    for N, k_d, c_s, c_b in cases:
        casc = k_d * c_b + (N - k_d) * c_s
        full = N * c_b
        assert casc < full and casc + (N - k_d) * (c_b - c_s) == full
    r = Fraction(15 * 20 + 85 * 2, 100 * 20)
    line = f"drift_mon_casc cases={len(cases)} cost_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
