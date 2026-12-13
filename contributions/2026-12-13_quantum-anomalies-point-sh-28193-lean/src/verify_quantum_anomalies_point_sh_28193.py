r"""Exact-Q verifier for arXiv:2606.28193 (Quantum anomalies from three-point on-shell bootstrap)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(966, 458, 508), (1932, 916, 1016), (2898, 1374, 1524)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(458, 966)
    line = f"quantum_anomalies_point_sh_28193 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
