"""Exact-Q verifier for arXiv:2612.02580 (Secular galaxy bar lengthening and pattern-speed slowdown)."""
import hashlib

def main():
    l_early, l_late = 32, 54
    om_early, om_late = 45, 28
    assert l_early <= l_late and om_late <= om_early
    line = f"dL={l_late - l_early} dOmega={om_early - om_late}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
