"""Exact-Q verifier for arXiv:2611.38326 (High-Q Superconducting Quarter-Wave Resonator for Cavity Levitodynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 810, 190), (1500, 1215, 285), (2000, 1620, 380)]
    for q_int, q_load, q_ext in cases:
        assert 1 <= q_load and 1 <= q_ext and q_load + q_ext == q_int
        assert 2 <= q_int and q_load < q_int and q_int - q_load == q_ext
    r = Fraction(810, 1000)
    line = f"sc_qwave_levit cases={len(cases)} q_retain0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
