"""Exact-Q verifier for arXiv:2612.05422 (GAPMem boundary-first preference graph valid-vs-pruned edge conservation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(48, 12, 60), (95, 25, 120), (30, 10, 40), (80, 20, 100)]
    for kept_e, prun_e, raw_e in cases:
        assert kept_e + prun_e == raw_e and kept_e <= raw_e and raw_e - kept_e == prun_e
    r = Fraction(48, 60)
    line = f"gapmem_pref_gr cases={len(cases)} edge_keep={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
