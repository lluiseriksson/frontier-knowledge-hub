"""Exact-Q verifier for arXiv:2612.01279 (SGCT acoustic source counting absolute count error symmetry)."""
import hashlib

def main():
    k_true, k_pred = 4, 3
    mae = abs(k_true - k_pred)
    assert mae == 1 and mae == abs(k_pred - k_true)
    line = f"true_sources={k_true} pred_sources={k_pred} abs_err={mae}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
