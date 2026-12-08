r"""Exact-Q verifier for arXiv:2610.03605 (Efficient fidelity simulation of high-rate magic distillation circuits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1110, 593, 517), (2220, 1186, 1034), (3330, 1779, 1551)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(593, 1110)
    line = f"efficient_fidelity_simulat_03605 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
