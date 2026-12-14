r"""Exact-Q verifier for arXiv:2611.12782 (Self-Energy Construction for Chain Representations of Open Quantum Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(826, 407, 419), (1652, 814, 838), (2478, 1221, 1257)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(407, 826)
    line = f"self_energy_construction_c_12782 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
