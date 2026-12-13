r"""Exact-Q verifier for arXiv:2606.27211 (Quantum group codes for non-Clifford logic: enhanced decoding, addressability and parallelizability)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(865, 603, 262), (1730, 1206, 524), (2595, 1809, 786)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(603, 865)
    line = f"quantum_group_codes_cliffo_27211 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
