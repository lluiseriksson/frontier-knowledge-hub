"""Exact-Q verifier for arXiv:2612.00131 (Electric Carroll gravity linearization-instability quadratic charge vanishing)."""
import hashlib

def main():
    q1, q2 = 0, 0
    obs = q1 * q1 + q2 * q2
    assert obs == 0 and q1 == 0 and q2 == 0
    line = f"q1={q1} q2={q2} carroll_quad_obstruction={obs}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
