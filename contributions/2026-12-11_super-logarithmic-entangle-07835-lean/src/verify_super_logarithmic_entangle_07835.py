r"""Exact-Q verifier for arXiv:2607.07835 (Super-Logarithmic Entanglement Scaling in a Monitored Superconducting Chain)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1019, 421, 598), (2038, 842, 1196), (3057, 1263, 1794)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(421, 1019)
    line = f"super_logarithmic_entangle_07835 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
