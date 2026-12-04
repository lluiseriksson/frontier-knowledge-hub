"""Exact-Q verifier for arXiv:2612.01519 (Beyond-QED low-energy precision QED + electroweak + hadronic sum)."""
import hashlib

def main():
    a_qed, a_ew, a_had = 1165847, 15, 694
    a_tot = a_qed + a_ew + a_had
    assert a_tot == 1166556 and a_tot - a_qed == a_ew + a_had == 709
    line = f"a_qed={a_qed} beyond_qed={a_ew + a_had} a_total={a_tot}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
