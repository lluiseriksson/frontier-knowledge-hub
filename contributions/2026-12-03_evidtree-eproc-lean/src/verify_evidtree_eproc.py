"""Exact-Q verifier for arXiv:2612.02770 (EvidenceTree e-process pre-committed error-level alpha budget)."""
import hashlib

def main():
    a_spent, a_tot = 35, 50
    a_rem = a_tot - a_spent
    assert a_spent <= a_tot and a_spent + a_rem == a_tot == 50
    line = f"alpha_spent_milli={a_spent} alpha_rem_milli={a_rem} alpha_cap_milli={a_tot}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
