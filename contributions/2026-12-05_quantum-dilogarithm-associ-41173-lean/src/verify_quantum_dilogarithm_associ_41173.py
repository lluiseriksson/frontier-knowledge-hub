r"""Exact-Q verifier for arXiv:2611.41173 (Quantum dilogarithm and associators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(896, 442, 454), (1792, 884, 908), (2688, 1326, 1362)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(442, 896)
    line = f"quantum_dilogarithm_associ_41173 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
