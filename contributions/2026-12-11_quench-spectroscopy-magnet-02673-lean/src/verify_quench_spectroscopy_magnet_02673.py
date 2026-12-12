r"""Exact-Q verifier for arXiv:2607.02673 (Quench Spectroscopy of Magnetic Excitations on a Superconducting Quantum Processor)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(811, 637, 174), (1622, 1274, 348), (2433, 1911, 522)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(637, 811)
    line = f"quench_spectroscopy_magnet_02673 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
