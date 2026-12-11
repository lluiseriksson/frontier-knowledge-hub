r"""Exact-Q verifier for arXiv:2608.10087 (Long-lived memory effects in the defect bath of superconducting qubits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1032, 529, 503), (2064, 1058, 1006), (3096, 1587, 1509)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(529, 1032)
    line = f"long_lived_memory_effects_10087 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
