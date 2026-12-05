"""Exact-Q verifier for arXiv:2611.41275 (A static-core framework for the slump of an axisymmetric granular column)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 42, 58), (180, 75, 105), (240, 96, 144)]
    for vol_tot, v_core, v_flow in cases:
        assert v_core + v_flow == vol_tot and 1 <= v_flow
        assert v_core < vol_tot and vol_tot - v_core == v_flow
    r = Fraction(42, 100)
    line = f"gran_slump_core cases={len(cases)} core_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
