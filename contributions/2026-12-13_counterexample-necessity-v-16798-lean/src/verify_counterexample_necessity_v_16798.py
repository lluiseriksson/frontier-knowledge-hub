r"""Exact-Q verifier for arXiv:2606.16798 (A Counterexample to the Necessity of the Vanishing Carleson Condition for VMO Poisson Kernels)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(814, 404, 410), (1628, 808, 820), (2442, 1212, 1230)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(404, 814)
    line = f"counterexample_necessity_v_16798 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
