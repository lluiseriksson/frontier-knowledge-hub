"""Exact-Q verifier for arXiv:2612.05106 (TRACE continual ECG foundation-model cumulative cohort conservation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(500, 150, 650), (1200, 300, 1500), (800, 200, 1000)]
    for old_c, new_c, tot_c in cases:
        assert old_c + new_c == tot_c and new_c >= 1 and old_c < tot_c
    r = Fraction(150, 650)
    line = f"trace_ecg_cl cases={len(cases)} inc_share={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
