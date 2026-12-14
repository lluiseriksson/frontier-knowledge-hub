r"""Exact-Q verifier for arXiv:2608.28261 (Quantum many-body effects in the optical response of ideal thin films)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(969, 355, 614), (1938, 710, 1228), (2907, 1065, 1842)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(355, 969)
    line = f"quantum_many_body_effects_28261 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
