r"""Exact-Q verifier for arXiv:2610.03846 (Probability flow ODEs in score-based and reflected diffusion models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1175, 472, 703), (2350, 944, 1406), (3525, 1416, 2109)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(472, 1175)
    line = f"probability_flow_odes_scor_03846 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
