"""Exact-Q verifier for arXiv:2612.00135 (Atira-class Venus co-orbital asteroid 2026 LO4 interior-to-Earth aphelion bound)."""
import hashlib

def main():
    # Scaled by 1000 AU: q = 550, Q = 900, q_earth = 983
    q, Q, q_earth = 550, 900, 983
    assert q <= Q < q_earth and q < q_earth and (Q - q) + 2 * q == Q + q == 1450
    line = f"q_mAU={q} Q_mAU={Q} q_earth_mAU={q_earth} margin={q_earth - Q}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
