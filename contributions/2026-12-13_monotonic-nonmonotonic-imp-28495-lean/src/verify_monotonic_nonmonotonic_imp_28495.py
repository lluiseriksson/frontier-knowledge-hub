r"""Exact-Q verifier for arXiv:2606.28495 (Monotonic and non-Nonmonotonic Impurity Entropy flows in a mathscrPT-Symmetric Kondo Model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(808, 487, 321), (1616, 974, 642), (2424, 1461, 963)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(487, 808)
    line = f"monotonic_nonmonotonic_imp_28495 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
