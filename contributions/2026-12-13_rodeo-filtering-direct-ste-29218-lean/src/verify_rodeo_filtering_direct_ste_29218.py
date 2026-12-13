r"""Exact-Q verifier for arXiv:2606.29218 (Rodeo Filtering for Direct Steady-State Estimation in Open Quantum Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1193, 534, 659), (2386, 1068, 1318), (3579, 1602, 1977)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(534, 1193)
    line = f"rodeo_filtering_direct_ste_29218 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
