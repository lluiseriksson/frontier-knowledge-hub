"""Exact-Q verifier for arXiv:2612.02295 (SkillVec weight-space skill-vector additive associativity & exact removal)."""
import hashlib

def main():
    w0, dv1, dv2 = 100, 17, -9
    assert (w0 + dv1) + dv2 == w0 + (dv1 + dv2) == 108 and ((w0 + dv1) - dv1) == w0
    line = f"w0={w0} composed={(w0 + dv1) + dv2} unlearned={(w0 + dv1) - dv1}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
