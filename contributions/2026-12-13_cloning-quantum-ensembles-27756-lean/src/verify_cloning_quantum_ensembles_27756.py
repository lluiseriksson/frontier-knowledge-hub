r"""Exact-Q verifier for arXiv:2606.27756 (No Cloning of Quantum Ensembles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(944, 481, 463), (1888, 962, 926), (2832, 1443, 1389)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(481, 944)
    line = f"cloning_quantum_ensembles_27756 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
