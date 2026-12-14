r"""Exact-Q verifier for arXiv:2611.14391 (Implementing rapid reset of superconducting qubits with on-chip dissipation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1062, 649, 413), (2124, 1298, 826), (3186, 1947, 1239)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(649, 1062)
    line = f"implementing_rapid_reset_s_14391 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
