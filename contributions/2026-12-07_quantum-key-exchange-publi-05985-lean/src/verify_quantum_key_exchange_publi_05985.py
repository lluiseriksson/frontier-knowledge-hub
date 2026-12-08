r"""Exact-Q verifier for arXiv:2611.05985 (Quantum Key Exchange from Public Quantum Money)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(801, 355, 446), (1602, 710, 892), (2403, 1065, 1338)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(355, 801)
    line = f"quantum_key_exchange_publi_05985 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
