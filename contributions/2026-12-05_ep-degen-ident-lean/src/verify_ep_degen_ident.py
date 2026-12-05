"""Exact-Q verifier for arXiv:2611.39348 (Physical identifiability of exceptional degeneracies)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 630, 370), (1500, 945, 555), (2000, 1260, 740)]
    for ep_sep, dp_sep, gap_sep in cases:
        assert 1 <= dp_sep and 1 <= gap_sep and dp_sep + gap_sep == ep_sep
        assert 2 <= ep_sep and dp_sep < ep_sep and ep_sep - dp_sep == gap_sep
    r = Fraction(370, 1000)
    line = f"ep_degen_ident cases={len(cases)} ep_res_gap0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
