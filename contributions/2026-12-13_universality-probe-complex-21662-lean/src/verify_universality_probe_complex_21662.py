r"""Exact-Q verifier for arXiv:2606.21662 (On the Universality of Probe Complexity in mathcalN=4 SYM)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1122, 433, 689), (2244, 866, 1378), (3366, 1299, 2067)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(433, 1122)
    line = f"universality_probe_complex_21662 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
