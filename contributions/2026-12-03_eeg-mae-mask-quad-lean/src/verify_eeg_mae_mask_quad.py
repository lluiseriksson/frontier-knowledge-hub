"""Exact-Q verifier for arXiv:2612.04233 (EEG MAE encoder quadratic attention masking savings)."""
import hashlib
from fractions import Fraction

def main():
    l_patches, m_masked = 200, 150  # 75% masking
    vis = l_patches - m_masked
    saved = l_patches**2 - vis**2
    assert saved == m_masked * (2 * l_patches - m_masked)
    speedup = Fraction(l_patches**2, vis**2)
    assert speedup == Fraction(16, 1)
    line = f"L={l_patches} vis={vis} saved_pairs={saved} attn_speedup={speedup}x"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
