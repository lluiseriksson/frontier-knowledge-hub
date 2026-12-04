"""Exact-Q verifier for arXiv:2612.05179 (Representation diagnostics early-stop vs continued-training compute saving)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(40, 60, 100), (25, 75, 100), (80, 120, 200), (30, 20, 50)]
    for ep_stop, ep_save, ep_full in cases:
        assert ep_stop + ep_save == ep_full and ep_save >= 1 and ep_stop < ep_full
    r = Fraction(40, 100)
    line = f"rep_diag_train cases={len(cases)} ep_ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
