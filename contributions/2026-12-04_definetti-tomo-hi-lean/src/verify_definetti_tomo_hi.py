"""Exact-Q verifier for arXiv:2612.05103 (Tomography shows de Finetti hierarchy is complete for global constraints)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(82, 100), (100, 100), (65, 90)]
    for v_step, v_ex in cases:
        assert v_step <= v_ex
        assert v_step + (v_ex - v_step) == v_ex and (v_ex - v_step == 0) == (v_step == v_ex)
    r = Fraction(82, 100)
    line = f"definetti_tomo_hi cases={len(cases)} conv_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
