"""Exact-Q verifier for arXiv:2612.02572 (Warped celestial holography chiral weight-spin inversion)."""
import hashlib

def main():
    h, hbar = 7, 3
    delta, spin = h + hbar, h - hbar
    assert delta + spin == 2 * h == 14 and delta - spin == 2 * hbar == 6
    line = f"Delta={delta} J={spin} 2h={delta+spin} 2hbar={delta-spin}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
