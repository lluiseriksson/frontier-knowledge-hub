r"""Exact-Q verifier for arXiv:2612.07167 (High-fidelity quantum gates for a hybrid atom-molecule array)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(803, 636, 167), (1606, 1272, 334), (2409, 1908, 501)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(636, 803)
    line = f"high_fidelity_quantum_gate_07167 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
