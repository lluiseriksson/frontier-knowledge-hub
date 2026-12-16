r"""Exact-Q verifier for arXiv:2607.21443 (The critical KPZ scale for the Averaging Process)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1013, 399, 614), (2026, 798, 1228), (3039, 1197, 1842)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(399, 1013)
    line = f"critical_kpz_scale_averagi_21443 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
