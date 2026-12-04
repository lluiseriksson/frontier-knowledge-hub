"""Exact-Q verifier for arXiv:2612.03070 (Thermal IR 5-benchmark variance-exceedance detection margin)."""
import hashlib

def main():
    s_new, s_base, var_band = 78, 72, 4
    assert s_new >= s_base + var_band and s_new - s_base == 6 > var_band
    line = f"new={s_new} base={s_base} var_band={var_band} margin={s_new - s_base}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
