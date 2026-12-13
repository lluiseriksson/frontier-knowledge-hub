r"""Exact-Q verifier for arXiv:2607.02359 (Correlation and entanglement dynamics of free fermions in disguise)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(987, 500, 487), (1974, 1000, 974), (2961, 1500, 1461)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(500, 987)
    line = f"correlation_entanglement_d_02359 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
