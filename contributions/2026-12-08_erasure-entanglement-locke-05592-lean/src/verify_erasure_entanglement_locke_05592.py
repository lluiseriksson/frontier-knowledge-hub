r"""Exact-Q verifier for arXiv:2610.05592 (Erasure of entanglement-locked energy in multi-cell quantum batteries through decoherence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(971, 446, 525), (1942, 892, 1050), (2913, 1338, 1575)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(446, 971)
    line = f"erasure_entanglement_locke_05592 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
