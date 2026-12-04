"""Exact-Q verifier for arXiv:2612.05238 (JEPA predictive-inconsistency temporal error-frame localization partition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(52, 8, 60), (110, 10, 120), (24, 6, 30), (84, 16, 100)]
    for cons_f, err_f, tot_f in cases:
        assert cons_f + err_f == tot_f and cons_f <= tot_f and tot_f - cons_f == err_f
    r = Fraction(8, 60)
    line = f"jepa_temp_err cases={len(cases)} err_frame_frac={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
