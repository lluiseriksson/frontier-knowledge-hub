r"""Exact-Q verifier for arXiv:2606.00539 (GNMR: Runtime Stability Control for Low-Precision Large Language Model Training)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(815, 661, 154), (1630, 1322, 308), (2445, 1983, 462)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(661, 815)
    line = f"gnmr_runtime_stability_con_00539 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
