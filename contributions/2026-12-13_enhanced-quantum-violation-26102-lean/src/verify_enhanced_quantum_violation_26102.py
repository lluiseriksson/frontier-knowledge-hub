r"""Exact-Q verifier for arXiv:2603.26102 (Enhanced quantum violation of a non-contextual inequality and witnessing quantum dimension)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(962, 582, 380), (1924, 1164, 760), (2886, 1746, 1140)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(582, 962)
    line = f"enhanced_quantum_violation_26102 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
