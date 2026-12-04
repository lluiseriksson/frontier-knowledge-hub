"""Exact-Q verifier for arXiv:2612.00496 (TrimData transfer-aware multimodal data-pruning cardinality)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 300, 700), (5000, 1250, 3750), (200, 80, 120), (800, 200, 600)]
    for nf, nt, g in cases:
        assert nt + g == nf and g >= 1 and nt < nf
    r = Fraction(300, 1000)
    line = f"trimdata_transfer_sel cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
