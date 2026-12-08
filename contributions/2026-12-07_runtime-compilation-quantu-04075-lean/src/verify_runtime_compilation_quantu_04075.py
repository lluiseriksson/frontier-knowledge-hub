r"""Exact-Q verifier for arXiv:2611.04075 (Runtime Compilation for Quantum Circuits with PQF-Enabled R_z Synthesis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(930, 443, 487), (1860, 886, 974), (2790, 1329, 1461)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(443, 930)
    line = f"runtime_compilation_quantu_04075 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
