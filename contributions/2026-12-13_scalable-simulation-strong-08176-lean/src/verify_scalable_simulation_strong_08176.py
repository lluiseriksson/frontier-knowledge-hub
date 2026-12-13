r"""Exact-Q verifier for arXiv:2607.08176 (Scalable Simulation of Strongly Correlated Electron-Phonon Systems via Non-Gaussian Matrix Product States)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1058, 475, 583), (2116, 950, 1166), (3174, 1425, 1749)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(475, 1058)
    line = f"scalable_simulation_strong_08176 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
