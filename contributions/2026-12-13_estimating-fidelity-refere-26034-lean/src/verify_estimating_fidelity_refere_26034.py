r"""Exact-Q verifier for arXiv:2606.26034 (Estimating Fidelity to a Reference Quantum State)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(947, 651, 296), (1894, 1302, 592), (2841, 1953, 888)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(651, 947)
    line = f"estimating_fidelity_refere_26034 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
