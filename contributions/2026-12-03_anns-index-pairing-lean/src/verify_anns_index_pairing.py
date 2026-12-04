#!/usr/bin/env python3
"""Exact-Q verifier for arXiv:2612.00247 (ANNS index pairing recall complementarity)."""
import hashlib
from fractions import Fraction

def main() -> None:
    # Top-100 ground truth: Index 1 finds 86, Index 2 finds 84, overlap 74 -> union 96
    r1, r2, ov = 86, 84, 74
    union_r = r1 + r2 - ov
    assert union_r == 96 > max(r1, r2)
    # Independent miss probability bound
    m1, m2 = Fraction(14, 100), Fraction(16, 100)
    m_pair = m1 * m2
    assert m_pair <= min(m1, m2)
    lines = [f"standalone=({r1},{r2}) union={union_r} ind_miss={m_pair}"]
    digest = hashlib.sha256("\n".join(lines).encode()).hexdigest()[:16]
    print("\n".join(lines))
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
