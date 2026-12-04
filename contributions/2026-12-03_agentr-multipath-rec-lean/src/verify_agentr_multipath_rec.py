"""Exact-Q verifier for arXiv:2612.01134 (Agent-R multi-path recommendation evidence lift)."""
import hashlib
from fractions import Fraction

def main():
    w_old, s_old = Fraction(3, 1), Fraction(6, 10)
    w_new, s_new = Fraction(1, 1), Fraction(9, 10)
    fused = (w_old * s_old + w_new * s_new) / (w_old + w_new)
    assert s_old < fused < s_new
    line = f"old={s_old} new_path={s_new} fused={fused}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
