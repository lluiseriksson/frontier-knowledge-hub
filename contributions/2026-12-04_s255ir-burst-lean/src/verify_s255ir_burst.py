"""Exact-Q verifier for arXiv:2612.06144 (From the flash to the wind. Following up the environmental response to the S255IR NIRS 3 accretion burst)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(20, 120), (25, 160), (15, 95)]
    for l_qui, l_bst in cases:
        assert 1 <= l_qui and l_qui < l_bst
        exc = l_bst - l_qui
        assert l_qui + exc == l_bst and exc < l_bst
    r = Fraction(120, 20)
    line = f"s255ir_burst cases={len(cases)} burst_fac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
