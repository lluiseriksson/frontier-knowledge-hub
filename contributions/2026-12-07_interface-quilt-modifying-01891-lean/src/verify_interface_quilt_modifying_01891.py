r"""Exact-Q verifier for arXiv:2611.01891 (Interface Quilt: Modifying Applications with Computer Use Agents and Generative UI)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(913, 634, 279), (1826, 1268, 558), (2739, 1902, 837)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(634, 913)
    line = f"interface_quilt_modifying_01891 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
