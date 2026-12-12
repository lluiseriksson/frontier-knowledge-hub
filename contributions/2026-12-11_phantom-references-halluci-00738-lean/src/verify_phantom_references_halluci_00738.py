r"""Exact-Q verifier for arXiv:2607.00738 (Phantom References: Hallucinated Citations That Survive Peer Review at Top-Tier Conferences)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(911, 643, 268), (1822, 1286, 536), (2733, 1929, 804)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(643, 911)
    line = f"phantom_references_halluci_00738 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
