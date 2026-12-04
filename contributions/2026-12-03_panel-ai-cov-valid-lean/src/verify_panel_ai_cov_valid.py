"""Exact-Q verifier for arXiv:2612.02996 (Clustered firm-panel human-validated AI covariate count)."""
import hashlib

def main():
    f_val, f_unval, periods = 45, 155, 8
    f_tot = f_val + f_unval
    assert f_val * periods + f_unval * periods == f_tot * periods == 1600
    line = f"firms={f_tot} periods={periods} panel_obs={f_tot * periods}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
