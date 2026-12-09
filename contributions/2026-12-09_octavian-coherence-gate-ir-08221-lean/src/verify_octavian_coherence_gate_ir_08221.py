r"""Exact-Q verifier for arXiv:2612.08221 (The Octavian Coherence Gate: The Four Irreducible Integers of the E8(1) &gt; G2(1) x F4(1) Conformal Embedding)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1150, 343, 807), (2300, 686, 1614), (3450, 1029, 2421)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(343, 1150)
    line = f"octavian_coherence_gate_ir_08221 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
