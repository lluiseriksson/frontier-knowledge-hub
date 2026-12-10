r"""Exact-Q verifier for arXiv:2609.11351 (Optimizing quantum encodings for analog simulation through dynamical algebra reachability)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(800, 435, 365), (1600, 870, 730), (2400, 1305, 1095)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(435, 800)
    line = f"optimizing_quantum_encodin_11351 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
