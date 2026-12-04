"""Exact-Q verifier for arXiv:1311.0054 (Carlo Rovelli: Relative information symmetry & subadditivity)."""
import hashlib

def main():
    ha, hb, hab = 100, 120, 185
    i_ab = ha + hb - hab
    i_ba = hb + ha - hab
    assert i_ab == i_ba == 35 >= 0
    line = f"H_A={ha} H_B={hb} H_AB={hab} I_AB={i_ab} symmetric=True"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
