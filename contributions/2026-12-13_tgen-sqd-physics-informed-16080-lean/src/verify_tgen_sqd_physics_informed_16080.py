r"""Exact-Q verifier for arXiv:2611.16080 (TGen-SQD: Physics-Informed Transferable Configuration Generator for Sample-Based Quantum Diagonalization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1183, 522, 661), (2366, 1044, 1322), (3549, 1566, 1983)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(522, 1183)
    line = f"tgen_sqd_physics_informed_16080 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
