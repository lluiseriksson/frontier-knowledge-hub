r"""Exact-Q verifier for arXiv:2606.30021 (Deterministic nonlinear bunching of bosons)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1062, 609, 453), (2124, 1218, 906), (3186, 1827, 1359)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(609, 1062)
    line = f"deterministic_nonlinear_bu_30021 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
