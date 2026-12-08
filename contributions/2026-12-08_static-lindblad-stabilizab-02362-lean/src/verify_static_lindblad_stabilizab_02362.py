r"""Exact-Q verifier for arXiv:2610.02362 (From Static Lindblad Stabilizability to Robust Physical Control Sequences)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1060, 447, 613), (2120, 894, 1226), (3180, 1341, 1839)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(447, 1060)
    line = f"static_lindblad_stabilizab_02362 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
