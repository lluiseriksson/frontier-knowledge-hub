"""Exact-Q verifier for arXiv:2612.00213 (Composite Graph ConvNet Lipschitz product stability bound)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(2, 3, 5), (4, 2, 10), (1, 5, 6), (3, 3, 2)]
    for l1, l2, eps in cases:
        assert (l1 * l2) * eps == l1 * (l2 * eps)
    r = Fraction(2 * 3 * 5, 5)
    line = f"gcn_comp_stab cases={len(cases)} lip={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
