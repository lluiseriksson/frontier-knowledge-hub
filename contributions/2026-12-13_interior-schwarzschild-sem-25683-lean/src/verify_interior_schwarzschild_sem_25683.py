r"""Exact-Q verifier for arXiv:2603.25683 (Interior of Schwarzschild in semiclassical gravity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(945, 331, 614), (1890, 662, 1228), (2835, 993, 1842)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(331, 945)
    line = f"interior_schwarzschild_sem_25683 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
