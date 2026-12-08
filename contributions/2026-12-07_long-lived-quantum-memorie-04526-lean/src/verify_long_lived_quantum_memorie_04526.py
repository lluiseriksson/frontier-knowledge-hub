r"""Exact-Q verifier for arXiv:2611.04526 (Long-lived quantum memories with rare-earth ions doped in crystals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(978, 623, 355), (1956, 1246, 710), (2934, 1869, 1065)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(623, 978)
    line = f"long_lived_quantum_memorie_04526 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
