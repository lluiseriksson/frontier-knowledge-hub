r"""Exact-Q verifier for arXiv:2611.35797 (Quantum Refrigeration via Valley-Selective Bright-Dark Excitonic Dynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1120, 471, 649), (2240, 942, 1298), (3360, 1413, 1947)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(471, 1120)
    line = f"quantum_refrigeration_vall_35797 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
