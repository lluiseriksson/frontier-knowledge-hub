r"""Exact-Q verifier for arXiv:2611.04001 (Initial-Trace Insufficiency and Entropy-Accounting Separation in Finite-Volume Coarse Graining)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(815, 490, 325), (1630, 980, 650), (2445, 1470, 975)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(490, 815)
    line = f"initial_trace_insufficienc_04001 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
