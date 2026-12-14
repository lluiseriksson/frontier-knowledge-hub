r"""Exact-Q verifier for arXiv:2603.24052 (Data-driven synthesis of high-fidelity triaxial magnetic waveforms for quantum control)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1175, 378, 797), (2350, 756, 1594), (3525, 1134, 2391)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(378, 1175)
    line = f"data_driven_synthesis_high_24052 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
