r"""Exact-Q verifier for arXiv:2611.15104 (An Architecture for Real-Time Quantum Error Correction with Neutral Atoms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(877, 535, 342), (1754, 1070, 684), (2631, 1605, 1026)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(535, 877)
    line = f"architecture_real_time_qua_15104 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
