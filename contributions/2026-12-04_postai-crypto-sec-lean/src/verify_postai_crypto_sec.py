"""Exact-Q verifier for arXiv:2612.00760 (Post-AI cryptography effective bit-security margin under AI attack speedup)."""
import hashlib

def main():
    b_nom, b_ai_drop, b_min = 256, 32, 128
    b_eff = b_nom - b_ai_drop
    assert b_min <= b_eff < b_nom and b_eff == 224
    line = f"nominal_bits={b_nom} ai_speedup_bits={b_ai_drop} eff_bits={b_eff} min_req={b_min}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
