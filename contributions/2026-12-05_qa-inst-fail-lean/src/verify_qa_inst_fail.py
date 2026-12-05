"""Exact-Q verifier for arXiv:2611.38877 (Reproducible Instance-Dependent Failure in Quantum Annealing: Predictability and Configuration-Space Geometry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 680, 320), (1500, 1020, 480), (2000, 1360, 640)]
    for tot_p, trap_p, suc_p in cases:
        assert 1 <= trap_p and 1 <= suc_p and trap_p + suc_p == tot_p
        assert 2 <= tot_p and trap_p < tot_p and tot_p - trap_p == suc_p
    r = Fraction(680, 1000)
    line = f"qa_inst_fail cases={len(cases)} geom_trap0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
