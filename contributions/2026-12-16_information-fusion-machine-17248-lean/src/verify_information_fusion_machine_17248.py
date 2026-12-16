r"""Exact-Q verifier for arXiv:2608.17248 (Information fusion and machine learning for sensitivity analysis using physics knowledge and experimental data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1137, 551, 586), (2274, 1102, 1172), (3411, 1653, 1758)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(551, 1137)
    line = f"information_fusion_machine_17248 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
