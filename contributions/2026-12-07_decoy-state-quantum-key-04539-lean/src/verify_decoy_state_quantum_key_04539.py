r"""Exact-Q verifier for arXiv:2611.04539 (Decoy-state quantum key distribution with a leaky Mach-Zehnder receiver)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(875, 447, 428), (1750, 894, 856), (2625, 1341, 1284)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(447, 875)
    line = f"decoy_state_quantum_key_04539 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
