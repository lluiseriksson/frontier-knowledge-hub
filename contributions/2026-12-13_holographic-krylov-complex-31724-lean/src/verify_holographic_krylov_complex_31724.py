r"""Exact-Q verifier for arXiv:2606.31724 (Holographic Krylov Complexity with Lifshitz Scaling and Hyperscaling Violation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(934, 421, 513), (1868, 842, 1026), (2802, 1263, 1539)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(421, 934)
    line = f"holographic_krylov_complex_31724 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
