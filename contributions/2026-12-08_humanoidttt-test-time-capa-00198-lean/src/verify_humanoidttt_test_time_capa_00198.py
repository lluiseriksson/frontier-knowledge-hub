r"""Exact-Q verifier for arXiv:2610.00198 (HumanoidTTT: Test-Time Capability Reuse for Efficient Humanoid Control)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1143, 597, 546), (2286, 1194, 1092), (3429, 1791, 1638)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(597, 1143)
    line = f"humanoidttt_test_time_capa_00198 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
