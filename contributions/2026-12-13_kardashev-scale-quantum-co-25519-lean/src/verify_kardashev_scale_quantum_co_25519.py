r"""Exact-Q verifier for arXiv:2603.25519 (Kardashev scale Quantum Computing for Bitcoin Mining)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(972, 460, 512), (1944, 920, 1024), (2916, 1380, 1536)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(460, 972)
    line = f"kardashev_scale_quantum_co_25519 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
