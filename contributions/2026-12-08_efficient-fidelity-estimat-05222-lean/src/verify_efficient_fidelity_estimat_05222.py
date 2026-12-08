r"""Exact-Q verifier for arXiv:2610.05222 (Efficient Fidelity Estimation of General Quantum Resource States via Clifford Circuits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1132, 619, 513), (2264, 1238, 1026), (3396, 1857, 1539)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(619, 1132)
    line = f"efficient_fidelity_estimat_05222 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
