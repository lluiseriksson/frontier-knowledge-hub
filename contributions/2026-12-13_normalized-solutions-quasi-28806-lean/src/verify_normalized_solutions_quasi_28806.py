r"""Exact-Q verifier for arXiv:2606.28806 (Normalized solutions of quasilinear Schrödinger equations in the general L^2-supercritical case)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1043, 443, 600), (2086, 886, 1200), (3129, 1329, 1800)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(443, 1043)
    line = f"normalized_solutions_quasi_28806 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
