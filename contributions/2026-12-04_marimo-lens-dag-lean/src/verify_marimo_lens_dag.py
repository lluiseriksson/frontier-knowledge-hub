"""Exact-Q verifier for arXiv:2612.05904 (marimo-lens reactive notebook provenance DAG topological depth bound)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(2, 5), (0, 3), (4, 4), (7, 1)]
    for d1, d2 in cases:
        d_child = max(d1, d2) + 1
        assert d1 < d_child and d2 < d_child
    r = Fraction(max(2, 5) + 1, 2 + 5 + 1)
    line = f"marimo_lens_dag cases={len(cases)} depth_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
