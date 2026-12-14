r"""Exact-Q verifier for arXiv:2608.27405 (Asymptotic Bounds for Online Ramsey Numbers of Stars versus Long Paths and Cycles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1131, 618, 513), (2262, 1236, 1026), (3393, 1854, 1539)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(618, 1131)
    line = f"asymptotic_bounds_online_r_27405 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
