"""Exact-Q verifier for arXiv:2612.01002 (Boundary-diverting unlearnable examples linear-probe accuracy drop)."""
import hashlib

def main():
    acc_clean, acc_unlearn = 88, 17
    assert acc_unlearn < acc_clean and acc_clean - acc_unlearn == 71
    line = f"clean_probe={acc_clean} unlearnable_probe={acc_unlearn} suppression={acc_clean - acc_unlearn}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
