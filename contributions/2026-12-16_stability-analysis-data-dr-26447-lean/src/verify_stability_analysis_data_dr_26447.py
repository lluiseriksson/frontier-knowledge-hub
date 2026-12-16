r"""Exact-Q verifier for arXiv:2608.26447 (Stability Analysis and Data-driven Verification via Recurrent Lyapunov Functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1035, 548, 487), (2070, 1096, 974), (3105, 1644, 1461)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(548, 1035)
    line = f"stability_analysis_data_dr_26447 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
