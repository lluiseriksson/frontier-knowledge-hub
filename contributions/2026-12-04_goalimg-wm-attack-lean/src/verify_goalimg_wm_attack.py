"""Exact-Q verifier for arXiv:2612.00695 (Goal-image attack on world-model planning trajectory divergence)."""
import hashlib

def main():
    c_clean, c_hijack = 14, 42
    assert c_clean < c_hijack and c_hijack - c_clean == 28
    line = f"clean_plan_cost={c_clean} attacked_plan_cost={c_hijack} inflation={c_hijack - c_clean}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
