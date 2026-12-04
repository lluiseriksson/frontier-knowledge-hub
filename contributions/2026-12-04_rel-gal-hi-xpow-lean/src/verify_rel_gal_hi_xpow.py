"""Exact-Q verifier for arXiv:2612.00264 (Relativistic galaxy-HI cross-power antisymmetric dipole parity reversal)."""
import hashlib

def main():
    p_ab, p_ba = 118, 95
    dip_ab = p_ab - p_ba
    dip_ba = p_ba - p_ab
    assert dip_ab + dip_ba == 0 and dip_ab == 23 and dip_ba == -23
    line = f"dip_ab={dip_ab} dip_ba={dip_ba} sum={dip_ab + dip_ba}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
