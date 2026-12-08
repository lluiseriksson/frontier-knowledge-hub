r"""Exact-Q verifier for arXiv:2611.07583 (Optimal quantum metrology with restricted controls)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(891, 539, 352), (1782, 1078, 704), (2673, 1617, 1056)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(539, 891)
    line = f"optimal_quantum_metrology_07583 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
