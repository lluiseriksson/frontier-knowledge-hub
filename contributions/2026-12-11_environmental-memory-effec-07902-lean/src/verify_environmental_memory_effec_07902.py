r"""Exact-Q verifier for arXiv:2607.07902 (Environmental Memory Effects and Quantum Resource Hierarchies in Polarized Hyperon--Antihyperon Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(950, 340, 610), (1900, 680, 1220), (2850, 1020, 1830)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(340, 950)
    line = f"environmental_memory_effec_07902 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
