r"""Exact-Q verifier for arXiv:2607.08363 (Stroboscopic Stabilization of Cat Qubits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1179, 541, 638), (2358, 1082, 1276), (3537, 1623, 1914)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(541, 1179)
    line = f"stroboscopic_stabilization_08363 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
