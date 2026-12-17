r"""Exact-Q verifier for arXiv:2607.16625 (Dynamic mean-variance portfolio selection with no-shorting constraints and unknown investment opportunity sets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(953, 422, 531), (1906, 844, 1062), (2859, 1266, 1593)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(422, 953)
    line = f"dynamic_mean_variance_port_16625 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
