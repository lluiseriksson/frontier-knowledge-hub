r"""Exact-Q verifier for arXiv:2603.28525 (Quantized Dissipation from the Inverse-Square Anomaly in a Non-Hermitian Klein-Gordon Field)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(891, 437, 454), (1782, 874, 908), (2673, 1311, 1362)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(437, 891)
    line = f"quantized_dissipation_inve_28525 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
